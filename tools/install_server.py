"""Install the locked server pack into a NeoForge instance."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
from http.client import HTTPException
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
from urllib.error import HTTPError
from urllib.parse import quote, urlsplit, urlunsplit
from urllib.request import Request, urlopen


BUNDLE = Path(__file__).resolve().parent
CHUNK = 1024 * 1024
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


def hash_stream(stream, output=None):
    hashes = {name: hashlib.new(name) for name in ("sha1", "sha256", "sha512")}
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


def download(url, target, expected):
    """Verify bytes before replacing the target, and retry transient transfer errors."""
    request = Request(url, headers={"User-Agent": "modpack-neoforge-1.21.1 release downloader"})
    for attempt in range(3):
        try:
            with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as output:
                pending = Path(output.name)
                try:
                    with urlopen(request, timeout=45) as stream:
                        if urlsplit(stream.geturl()).scheme != "https":
                            raise ValueError("download redirected away from HTTPS")
                        hashes, size = hash_stream(stream, output)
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


def fetch_mod(entry, target, *, strict_cache=False):
    url = source_url(entry)
    expected = {"sha256": entry["sha256"].lower()}
    source = entry["source"]
    if "sha512" in source:
        digest = source["sha512"]
        if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-fA-F]{128}", digest):
            raise ValueError(f"{entry['path']}: invalid source SHA-512")
        expected["sha512"] = digest.lower()
    try:
        if target.is_symlink() or (target.exists() and not target.is_file()):
            raise ValueError(f"refusing to replace non-regular file {target}")
        if target.is_file():
            with target.open("rb") as stream:
                hashes, size = hash_stream(stream)
            try:
                check_hashes(hashes, expected)
                return url, hashes, size
            except ValueError:
                if strict_cache:
                    raise
        hashes, size = download(url, target, expected)
        return url, hashes, size
    except (ValueError, OSError, HTTPException) as exc:
        raise ValueError(f"{entry['path']} ({url}): {exc}") from exc


def fetch_mods(entries, target_for, *, strict_cache=False):
    results, errors = {}, []
    with ThreadPoolExecutor(max_workers=10) as pool:
        jobs = [(entry, pool.submit(fetch_mod, entry, target_for(entry), strict_cache=strict_cache))
                for entry in entries if entry["source"] is not None]
        for entry, job in jobs:
            try:
                results[entry["side"], entry["path"]] = job.result()
            except (OSError, ValueError) as exc:
                errors.append(str(exc))
    if errors:
        raise ValueError(f"{len(errors)} mod download(s) failed:\n" + "\n".join(errors))
    return results


def instance_path(instance, relative):
    path = instance / relative
    if path.resolve() != path:
        raise ValueError(f"refusing to follow symlinks for {path}")
    return path


def apply_overrides(instance, force):
    overrides = BUNDLE / "overrides" / "server"
    if not overrides.is_dir():
        raise ValueError("bundle is missing overrides/server")
    for source in sorted(overrides.rglob("*")):
        if source.is_symlink():
            raise ValueError(f"unexpected symlink in overrides: {source}")
        if source.is_dir():
            continue
        target = instance_path(instance, source.relative_to(overrides))
        if target.exists() and not force:
            if not target.is_file():
                raise ValueError(f"expected an override file at {target}")
            print(f"Kept existing {target.relative_to(instance)}")
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)


def install_neoforge(instance, version):
    filename = f"neoforge-{version}-installer.jar"
    url = f"https://maven.neoforged.net/releases/net/neoforged/neoforge/{version}/{filename}"
    with tempfile.TemporaryDirectory() as directory:
        installer = Path(directory) / filename
        download(url, installer, {})
        subprocess.run(["java", "-jar", str(installer), "--installServer"], cwd=instance, check=True)


def install(args):
    from verify_pack import BASELINE, load_lock, verify

    expected = load_lock(BUNDLE / "pack.lock.json")["server"]
    instance = args.target.resolve()
    mods = instance_path(instance, "mods")
    mods.mkdir(parents=True, exist_ok=True)
    if not args.skip_neoforge:
        install_neoforge(instance, BASELINE["neoforge"])
    fetched = fetch_mods(expected.values(), lambda entry: instance / entry["path"])
    print(f"Checked {len(fetched)} downloadable server JAR(s)")
    apply_overrides(instance, args.force)
    properties = instance_path(instance, "server.properties")
    if not properties.exists():
        with properties.open("x", encoding="utf-8") as stream:
            stream.write("level-type=minecraft:normal\nlevel-name=world\n")

    manual = {path for path, entry in expected.items() if entry["source"] is None}
    errors = verify(instance, expected)
    for path in sorted(manual):
        if any(error == f"missing: {path}" or error.startswith((f"SHA256 mismatch: {path} (",
                                                                f"not a regular JAR file: {path}"))
               for error in errors):
            print(f"Manual install: obtain the exact locked JAR and place it at {instance / path} "
                  f"(SHA-256 {expected[path]['sha256']}).", file=sys.stderr)
    allowed = {f"missing: {path}" for path in manual} if args.allow_missing else set()
    for error in errors:
        print(error + (" (allowed manual install)" if error in allowed else ""), file=sys.stderr)
    if any(error not in allowed for error in errors):
        return 1

    if args.accept_eula:
        instance_path(instance, "eula.txt").write_text("eula=true\n", encoding="utf-8")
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
