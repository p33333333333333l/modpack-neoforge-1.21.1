"""Verify one side of a pack lock against an instance's top-level mods and locked packs."""

import argparse
import hashlib
import json
import re
import stat
import sys
from pathlib import Path


BASELINE = {"schema": 1, "minecraft": "1.21.1", "neoforge": "21.1.268", "java": 21}
SIDES = ("client", "server")
JAR_PATH = re.compile(r"mods/[^/\\:\x00-\x1f]+(?i:\.jar)")
# Resource, shader and data packs are client-only; extra user packs in these folders are allowed.
PACK_PATH = re.compile(r"(?:resourcepacks|shaderpacks|datapacks)/[^/\\:\x00-\x1f]+(?i:\.zip)")
SHA256 = re.compile(r"[0-9a-fA-F]{64}")


def load_lock(path):
    with path.open(encoding="utf-8") as stream:
        lock = json.load(stream)
    if not isinstance(lock, dict):
        raise ValueError("lock must be a JSON object")
    for key, expected in BASELINE.items():
        value = lock.get(key)
        if type(value) is not type(expected) or value != expected:
            raise ValueError(f"lock {key} must be {expected!r}")
    if not isinstance(lock.get("files"), list):
        raise ValueError("lock files must be an array")

    by_side = {side: {} for side in SIDES}
    seen = set()
    for index, entry in enumerate(lock["files"]):
        label = f"files[{index}]"
        if not isinstance(entry, dict):
            raise ValueError(f"{label} must be an object")
        side, target = entry.get("side"), entry.get("path")
        digest, version = entry.get("sha256"), entry.get("version")
        if side not in (*SIDES, "both"):
            raise ValueError(f"{label}.side must be client, server or both")
        if not isinstance(target, str) or not (
            JAR_PATH.fullmatch(target) or (side == "client" and PACK_PATH.fullmatch(target))
        ):
            raise ValueError(f"{label}.path must be mods/<name>.jar, or a client "
                             "resourcepacks/, shaderpacks/ or datapacks/ <name>.zip")
        if not isinstance(digest, str) or not SHA256.fullmatch(digest):
            raise ValueError(f"{label}.sha256 must be 64 hexadecimal digits")
        if not isinstance(version, str) or not version.strip():
            raise ValueError(f"{label}.version must be a non-empty string")
        if "source" not in entry or (
            entry["source"] is not None and not isinstance(entry["source"], dict)
        ):
            raise ValueError(f"{label}.source must be an object or null")
        for applicable in SIDES if side == "both" else (side,):
            identity = (applicable, target.casefold())
            if identity in seen:
                raise ValueError(f"duplicate {applicable} target: {target}")
            seen.add(identity)
            by_side[applicable][target] = entry
    for side, targets in by_side.items():
        if not any(JAR_PATH.fullmatch(target) for target in targets):
            raise ValueError(f"lock has no {side} JARs")
    return by_side


def sha256_of(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify(instance, expected):
    jars = {target: entry for target, entry in expected.items() if JAR_PATH.fullmatch(target)}
    packs = {target: entry for target, entry in expected.items() if target not in jars}
    errors = verify_jars(instance, jars)
    root = instance.resolve(strict=True)
    for target in sorted(packs):
        path = root / target
        if path.resolve() != path or not path.is_file() or path.is_symlink():
            errors.append(f"missing: {target}")
            continue
        wanted, got = packs[target]["sha256"].lower(), sha256_of(path)
        if got != wanted:
            errors.append(f"SHA256 mismatch: {target} (expected {wanted}, got {got})")
    return errors


def verify_jars(instance, expected):
    mods = instance.resolve(strict=True) / "mods"
    if mods.resolve(strict=True) != mods:
        raise ValueError(f"mods must be a directory inside the instance: {mods}")

    actual = {}
    for jar in mods.iterdir():
        if jar.name.lower().endswith(".jar"):
            mode = jar.lstat().st_mode
            if not stat.S_ISDIR(mode):
                actual[f"mods/{jar.name}"] = (jar, mode)

    errors = [f"missing: {target}" for target in sorted(expected.keys() - actual.keys())]
    errors.extend(f"extra: {target}" for target in sorted(actual.keys() - expected.keys()))
    for target in sorted(expected.keys() & actual.keys()):
        jar, mode = actual[target]
        if not stat.S_ISREG(mode):
            errors.append(f"not a regular JAR file: {target}")
            continue
        wanted = expected[target]["sha256"].lower()
        got = sha256_of(jar)
        if got != wanted:
            errors.append(f"SHA256 mismatch: {target} (expected {wanted}, got {got})")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lock", type=Path)
    parser.add_argument("side", choices=SIDES)
    parser.add_argument("instance", type=Path)
    args = parser.parse_args()
    try:
        expected = load_lock(args.lock)[args.side]
        errors = verify(args.instance, expected)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    unresolved = sum(entry["source"] is None for entry in expected.values())
    if unresolved:
        print(f"{args.side}: {unresolved} locked file(s) with source=null", file=sys.stderr)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    packs = sum(not JAR_PATH.fullmatch(target) for target in expected)
    print(f"{args.side}: verified {len(expected) - packs} JAR(s)"
          + (f" and {packs} pack(s)" if packs else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
