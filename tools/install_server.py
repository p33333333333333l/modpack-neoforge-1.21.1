"""Install the locked server pack into a NeoForge instance."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import hashlib
from http.client import HTTPException
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from urllib.error import HTTPError
from urllib.parse import quote, urlsplit, urlunsplit
from urllib.request import Request, urlopen


BUNDLE = Path(__file__).resolve().parent
CHUNK = 1024 * 1024
BUILD_HASHES = ("sha1", "sha256", "sha512")
# From the official NeoForge Maven .jar.sha256 sidecar for each installer.
NEOFORGE_INSTALLER_SHA256 = {
    "21.1.268": "6e9da1f350ab34b303ebdec2d446389bd176632d84b61f7ba52eb5a80086c8ff",
}
SOURCE_HOSTS = {
    "modrinth": {"cdn.modrinth.com"},
    "curseforge": {"edge.forgecdn.net", "mediafilez.forgecdn.net"},
    "github": {"github.com"},
}
# Self-hosted patched JARs may only come from this repository's release assets.
GITHUB_PREFIX = "/p33333333333333l/modpack-neoforge-1.21.1/releases/download/"


def source_url(entry):
    source = entry["source"]
    provider = source.get("provider")
    key = {"modrinth": "url", "curseforge": "download_url", "github": "url"}.get(provider)
    raw = source.get(key)
    if not isinstance(raw, str):
        raise ValueError(f"{entry['path']}: missing official download URL")
    parts = urlsplit(raw)
    if (parts.scheme != "https" or parts.netloc not in SOURCE_HOSTS[provider]
            or (provider == "github" and not parts.path.startswith(GITHUB_PREFIX))):
        raise ValueError(f"{entry['path']}: unsupported download URL {raw}")
    path = quote(parts.path, safe="/%!$&'()*+,;=:@")
    query = quote(parts.query, safe="/?%!$&'()*+,;=:@")
    return urlunsplit((parts.scheme, parts.netloc, path, query, ""))


def hash_stream(stream, output=None, *, algorithms=BUILD_HASHES):
    hashes = {name: hashlib.new(name) for name in algorithms}
    size = 0
    while chunk := stream.read(CHUNK):
        size += len(chunk)
        for digest in hashes.values():
            digest.update(chunk)
        if output is not None:
            output.write(chunk)
    return {name: digest.hexdigest() for name, digest in hashes.items()}, size


def check_hashes(hashes, expected):
    for name, digest in expected.items():
        if hashes[name] != digest:
            raise ValueError(f"{name.upper()} mismatch (expected {digest}, got {hashes[name]})")


def download(url, target, expected, *, algorithms=None):
    """Verify bytes before replacing the target, and retry transient transfer errors."""
    if algorithms is None:
        algorithms = expected
    request = Request(url, headers={"User-Agent": "modpack-neoforge-1.21.1 release downloader"})
    for attempt in range(3):
        try:
            with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as output:
                pending = Path(output.name)
                try:
                    with urlopen(request, timeout=45) as stream:
                        if urlsplit(stream.geturl()).scheme != "https":
                            raise ValueError("download redirected away from HTTPS")
                        hashes, size = hash_stream(stream, output, algorithms=algorithms)
                    check_hashes(hashes, expected)
                    output.close()
                    pending.replace(target)
                    return hashes, size
                finally:
                    output.close()
                    pending.unlink(missing_ok=True)
        except HTTPError as exc:
            if attempt == 2 or (exc.code not in (408, 429) and exc.code < 500):
                raise
        except (OSError, HTTPException):
            if attempt == 2:
                raise
        time.sleep(2 ** attempt)


def regular_file_mode(path):
    """Return the mode of an existing regular file, or None for a missing path."""
    try:
        mode = path.lstat().st_mode
    except FileNotFoundError:
        return None
    if not stat.S_ISREG(mode):
        raise ValueError(f"expected a regular file at {path}")
    return mode


def mod_hashes(entry):
    expected = {"sha256": entry["sha256"].lower()}
    source = entry["source"]
    if "sha512" in source:
        digest = source["sha512"]
        if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-fA-F]{128}", digest):
            raise ValueError(f"{entry['path']}: invalid source SHA-512")
        expected["sha512"] = digest.lower()
    return expected


def fetch_mod(entry, target, *, strict_cache=False):
    url = source_url(entry)
    expected = mod_hashes(entry)
    try:
        if regular_file_mode(target) is not None:
            with target.open("rb") as stream:
                hashes, size = hash_stream(stream)
            try:
                check_hashes(hashes, expected)
                return url, hashes, size
            except ValueError:
                if strict_cache:
                    raise
        hashes, size = download(url, target, expected, algorithms=BUILD_HASHES)
        return url, hashes, size
    except (ValueError, OSError, HTTPException) as exc:
        raise ValueError(f"{entry['path']} ({url}): {exc}") from exc


def run_mod_jobs(entries, submit):
    results, errors = {}, []
    with ThreadPoolExecutor(max_workers=10) as pool:
        jobs = [(entry, submit(pool, entry)) for entry in entries if entry["source"] is not None]
        for entry, job in jobs:
            try:
                results[entry["side"], entry["path"]] = job.result()
            except (OSError, ValueError) as exc:
                errors.append(str(exc))
    if errors:
        raise ValueError(f"{len(errors)} mod download(s) failed:\n" + "\n".join(errors))
    return results


def fetch_mods(entries, target_for, *, strict_cache=False):
    return run_mod_jobs(entries, lambda pool, entry: pool.submit(
        fetch_mod, entry, target_for(entry), strict_cache=strict_cache))


def stage_mod(entry, mods, staging):
    url = source_url(entry)
    expected = mod_hashes(entry)
    target = mods / Path(entry["path"]).name
    pending = staging / target.name
    try:
        if regular_file_mode(target) is not None:
            with target.open("rb") as stream:
                hashes, _ = hash_stream(stream, algorithms=expected)
            if hashes == expected:
                return None
        download(url, pending, expected)
        return pending, target
    except (ValueError, OSError, HTTPException) as exc:
        raise ValueError(f"{entry['path']} ({url}): {exc}") from exc


@contextmanager
def publish_mods(changes, mods):
    """Keep the old JARs until the published instance passes verification."""
    backups = Path(tempfile.mkdtemp(prefix=".jar-backups-", dir=mods)) if changes else None
    originals = {}
    published = []
    committed = False

    def commit():
        nonlocal committed
        committed = True

    try:
        for _, target in changes:
            if regular_file_mode(target) is None:
                continue
            backup = backups / target.name
            try:
                os.link(target, backup)
            except OSError:
                shutil.copy2(target, backup)
            originals[target] = backup
        for pending, target in changes:
            pending.replace(target)
            published.append(target)
        yield commit
    finally:
        rollback_errors = []
        if not committed:
            for target in reversed(published):
                try:
                    if target in originals:
                        originals[target].replace(target)
                    else:
                        target.unlink(missing_ok=True)
                except OSError as exc:
                    rollback_errors.append(str(exc))
        if rollback_errors:
            raise OSError(f"JAR rollback failed; recovery directory: {backups}\n" + "\n".join(rollback_errors))
        if backups is not None:
            shutil.rmtree(backups)


def instance_path(instance, relative):
    path = instance / relative
    if path.resolve() != path:
        raise ValueError(f"refusing to follow symlinks for {path}")
    return path


def plan_overrides(instance):
    overrides = BUNDLE / "overrides" / "server"
    if overrides.is_symlink() or not overrides.is_dir():
        raise ValueError("bundle must contain an overrides/server directory")
    files = []
    for source in sorted(overrides.rglob("*")):
        if stat.S_ISDIR(source.lstat().st_mode):
            continue
        regular_file_mode(source)
        relative = source.relative_to(overrides)
        target = instance_path(instance, relative)
        for parent in relative.parents:
            directory = instance / parent
            if directory.exists() and not directory.is_dir():
                raise ValueError(f"expected an override directory at {directory}")
        regular_file_mode(target)
        files.append((source, target))
    return files


@contextmanager
def atomic_output(target, mode):
    with tempfile.TemporaryDirectory(dir=target.parent) as directory:
        pending = Path(directory) / target.name
        with pending.open("wb") as output:
            yield output
            if mode is not None and os.name == "posix":
                os.fchmod(output.fileno(), mode & 0o777)
            output.flush()
            os.fsync(output.fileno())
        pending.replace(target)


def apply_overrides(instance, files, force):
    for source, target in files:
        target = instance_path(instance, target.relative_to(instance))
        mode = regular_file_mode(target)
        if mode is not None and not force:
            print(f"Kept existing {target.relative_to(instance)}")
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        with source.open("rb") as stream, atomic_output(target, mode) as output:
            shutil.copyfileobj(stream, output)


DEFAULT_SERVER_PROPERTIES = b"level-type=minecraft:normal\nlevel-name=world\ndifficulty=normal\n"
RESOURCE_PACK_PROMPT = {"text": "整合包补充汉化，接受后显示中文"}


def resource_pack_properties():
    path = BUNDLE / "server-resource-pack.json"
    if regular_file_mode(path) is None:
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if (not isinstance(data, dict) or not isinstance(data.get("url"), str) or not data["url"]
            or not isinstance(data.get("sha1"), str) or not re.fullmatch(r"[0-9a-f]{40}", data["sha1"])):
        raise ValueError(f"invalid resource pack URL or SHA-1 in {path.name}")
    return {
        "resource-pack": data["url"],
        "resource-pack-sha1": data["sha1"],
        "require-resource-pack": "false",
        "resource-pack-prompt": json.dumps(RESOURCE_PACK_PROMPT, ensure_ascii=False, separators=(",", ":")),
    }


def escape_property(value):
    # Java's Unicode escapes represent UTF-16 code units, including surrogate pairs.
    encoded = value.encode("utf-16-be")
    result = []
    for index in range(0, len(encoded), 2):
        code = (encoded[index] << 8) | encoded[index + 1]
        char = chr(code)
        if not 32 <= code <= 126:
            result.append(f"\\u{code:04x}")
        elif char in "\\:=#!" or (index == 0 and char == " "):
            result.append("\\" + char)
        else:
            result.append(char)
    return "".join(result).encode("ascii")


def property_records(text):
    """Yield raw bytes, logical key, last line ending and unfinished continuation."""
    lines = iter(re.findall(rb"([^\r\n]*)(\r\n|\r|\n)|([^\r\n]+)\Z", text))
    for body, ending, tail in lines:
        body = body or tail
        raw = [body + ending]
        logical = body.lstrip(b" \t\f")
        if not logical or logical.startswith((b"#", b"!")):
            yield raw[0], None, ending, False
            continue
        continued = (len(body) - len(body.rstrip(b"\\"))) % 2
        while continued:
            logical = logical[:-1]
            next_line = next(lines, None)
            if next_line is None:
                break
            body, ending, tail = next_line
            body = body or tail
            raw.append(body + ending)
            logical += body.lstrip(b" \t\f")
            continued = (len(body) - len(body.rstrip(b"\\"))) % 2
        match = re.match(rb"(?:\\.|[^\\ \t\f:=])+", logical)
        key = None
        if match:
            escapes = {"t": "\t", "n": "\n", "r": "\r", "f": "\f", "u": "\0"}
            key = re.sub(r"\\(?:u([0-9a-fA-F]{4})|(.))",
                         lambda item: chr(int(item[1], 16)) if item[1] else escapes.get(item[2], item[2]),
                         match[0].decode("latin-1"))
        yield b"".join(raw), key, ending, bool(continued)


def update_server_properties(path, values):
    mode = regular_file_mode(path)
    if mode is not None and not values:
        return
    text = path.read_bytes() if mode is not None else DEFAULT_SERVER_PROPERTIES
    entries = {key: key.encode("ascii") + b"=" + escape_property(value) for key, value in values.items()}
    parts, seen, updated = [], set(), set()
    continued = False
    for raw, key, ending, continued in property_records(text):
        if key in entries:
            seen.add(key)
            replacement = entries[key] + ending
            if replacement != raw:
                updated.add(key)
            raw = replacement
            continued = False
        parts.append(raw)
    missing = [key for key in entries if key not in seen]
    if missing:
        first_newline = re.search(rb"\r\n|\r|\n", text)
        newline = first_newline[0] if first_newline else b"\n"
        if parts and not parts[-1].endswith((b"\n", b"\r")):
            parts.append(newline)
        if continued:
            parts.append(ending or newline)
        parts.extend(entries[key] + newline for key in missing)
    if mode is None or missing or updated:
        with atomic_output(path, mode) as output:
            output.write(b"".join(parts))
        if updated:
            print(f"Updated {', '.join(key for key in entries if key in updated)} in {path.name}")
        if missing:
            print(f"Added {', '.join(missing)} to {path.name}")


def check_mod_targets(instance, mods, expected):
    if mods.exists():
        for jar in sorted(mods.iterdir()):
            relative = f"mods/{jar.name}"
            if (jar.name.lower().endswith(".jar") and relative not in expected
                    and not stat.S_ISDIR(jar.lstat().st_mode)):
                raise ValueError(f"extra: {relative}")
    for relative in expected:
        regular_file_mode(instance / relative)


def install_neoforge(instance, version):
    digest = NEOFORGE_INSTALLER_SHA256.get(version)
    if digest is None:
        raise ValueError(f"no pinned NeoForge installer SHA-256 for {version}")
    filename = f"neoforge-{version}-installer.jar"
    url = f"https://maven.neoforged.net/releases/net/neoforged/neoforge/{version}/{filename}"
    with tempfile.TemporaryDirectory() as directory:
        installer = Path(directory) / filename
        download(url, installer, {"sha256": digest})
        subprocess.run(["java", "-jar", str(installer), "--installServer"], cwd=instance, check=True)


# Country Roads: cap scan threads; deferAll lets chunks loaded by tickets (Infinite Railways)
# generate without waiting for road plans, the roads are painted in afterwards.
JVM_ARGS = ("-Dcountryroads.scanThreads=3", "-Dcountryroads.deferAll=true")


def ensure_jvm_args(path):
    mode = regular_file_mode(path)
    text = path.read_bytes() if mode is not None else b""
    keys = set()
    for line in text.splitlines():
        # Keep quoted arguments together, including spaces and '#' in values.
        for token in re.findall(rb'''(?:[^\s'"#]+|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')+|#''', line):
            if token == b"#":
                break
            keys.add(token.partition(b"=")[0].replace(b'"', b'').replace(b"'", b''))
    missing = [arg for arg in JVM_ARGS if arg.partition("=")[0].encode("ascii") not in keys]
    if missing:
        newline = b"\r\n" if b"\r\n" in text else b"\n"
        with atomic_output(path, mode) as output:
            output.write(text)
            if text and not text.endswith((b"\n", b"\r")):
                output.write(newline)
            for arg in missing:
                output.write(arg.encode("ascii") + newline)
        print(f"Added {' '.join(missing)} to {path.name}")


def check_manual_mods(instance, manual):
    from verify_pack import sha256_of

    errors = []
    for relative, entry in sorted(manual.items()):
        target = instance / relative
        if regular_file_mode(target) is None:
            errors.append(f"missing: {relative}")
            continue
        wanted, got = entry["sha256"].lower(), sha256_of(target)
        if wanted != got:
            errors.append(f"SHA256 mismatch: {relative} (expected {wanted}, got {got})")
    return errors


def report_mod_errors(instance, manual, errors, allowed):
    for path, entry in sorted(manual.items()):
        if any(error == f"missing: {path}" or error.startswith((f"SHA256 mismatch: {path} (",
                                                                f"not a regular JAR file: {path}"))
               for error in errors):
            print(f"Manual install: obtain the exact locked JAR and place it at {instance / path} "
                  f"(SHA-256 {entry['sha256']}).", file=sys.stderr)
    for error in errors:
        print(error + (" (allowed manual install)" if error in allowed else ""), file=sys.stderr)


def install(args):
    from verify_pack import BASELINE, load_lock, verify

    expected = load_lock(BUNDLE / "pack.lock.json")["server"]
    manual = {path: entry for path, entry in expected.items() if entry["source"] is None}
    allowed = {f"missing: {path}" for path in manual} if args.allow_missing else set()
    instance = args.target.resolve()
    mods = instance_path(instance, "mods")
    check_mod_targets(instance, mods, expected)
    overrides = plan_overrides(instance)
    regular_file_mode(instance_path(instance, "server.properties"))
    pack_properties = resource_pack_properties()
    regular_file_mode(instance_path(instance, "user_jvm_args.txt"))
    if args.accept_eula:
        regular_file_mode(instance_path(instance, "eula.txt"))
    errors = check_manual_mods(instance, manual)
    if any(error not in allowed for error in errors):
        report_mod_errors(instance, manual, errors, allowed)
        return 1

    mods.mkdir(parents=True, exist_ok=True)
    if not args.skip_neoforge:
        install_neoforge(instance, BASELINE["neoforge"])
    with tempfile.TemporaryDirectory(prefix=".jar-staging-", dir=mods) as directory:
        staging = Path(directory)
        staged = run_mod_jobs(expected.values(), lambda pool, entry: pool.submit(stage_mod, entry, mods, staging))
        changes = [change for change in staged.values() if change is not None]
        print(f"Checked {len(staged)} downloadable server JAR(s)")
        apply_overrides(instance, overrides, args.force)
        ensure_jvm_args(instance_path(instance, "user_jvm_args.txt"))
        update_server_properties(instance_path(instance, "server.properties"), pack_properties)

        with publish_mods(changes, mods) as commit:
            errors = verify(instance, expected)
            report_mod_errors(instance, manual, errors, allowed)
            if any(error not in allowed for error in errors):
                return 1
            if args.accept_eula:
                instance_path(instance, "eula.txt").write_text("eula=true\n", encoding="utf-8")
            commit()
    print(f"server: verified {len(expected) - len(errors)} of {len(expected)} locked JAR(s)")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="NeoForge instance directory")
    parser.add_argument("--skip-neoforge", action="store_true", help="skip NeoForge installation")
    parser.add_argument("--force", action="store_true", help="replace existing files covered by overrides")
    parser.add_argument("--accept-eula", action="store_true", help="accept the Minecraft EULA and write eula.txt")
    parser.add_argument("--allow-missing", action="store_true", help="allow missing source=null JARs only")
    try:
        return install(parser.parse_args())
    except (ValueError, OSError, RuntimeError, HTTPException, subprocess.CalledProcessError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
