#!/usr/bin/env python3
import argparse
import os
from pathlib import Path
import subprocess
import tempfile
from zipfile import ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parent
NEOFORGE = Path("net/neoforged/neoforge/21.1.268")
LOADER = Path("net/neoforged/fancymodloader/loader/4.0.45/loader-4.0.45.jar")


def main():
    parser = argparse.ArgumentParser(description="Build the Wanzi compatibility mod offline with JDK 21.")
    parser.add_argument("--java-home", type=Path, required=True)
    parser.add_argument("--libraries", type=Path, required=True, help="Installed NeoForge 21.1.268 libraries root")
    parser.add_argument("--side", choices=("client", "server"), required=True)
    parser.add_argument("--classpath", action="append", type=Path, default=[], metavar="JAR")
    parser.add_argument("--output", type=Path, default=ROOT.parent.parent / "dist/wanzi-compat-1.0.0.jar")
    args = parser.parse_args()

    classpath = [args.libraries / rel for rel in (
        NEOFORGE / f"neoforge-21.1.268-{args.side}.jar",
        Path(f"net/minecraft/{args.side}/1.21.1-20240808.144430/{args.side}-1.21.1-20240808.144430-srg.jar"),
        NEOFORGE / "neoforge-21.1.268-universal.jar",
        LOADER,
        Path("net/neoforged/mergetool/2.0.0/mergetool-2.0.0-api.jar"),
    )] + args.classpath
    for entry in classpath:
        if not entry.is_file():
            parser.error(f"missing compile dependency: {entry}")

    javac = args.java_home / "bin/javac"
    version = subprocess.check_output([javac, "-version"], text=True).strip()
    if version.split()[1].split(".")[0] != "21":
        parser.error(f"JDK 21 is required, found {version}")
    sources = sorted((ROOT / "src/main/java").rglob("*.java"))
    resources = ROOT / "src/main/resources"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="wanzi-compat-", dir=args.output.parent) as temporary:
        work = Path(temporary)
        classes = work / "classes"
        subprocess.run([
            javac, "--release", "21", "-proc:none", "-g:none", "-encoding", "UTF-8",
            "-classpath", os.pathsep.join(map(os.fspath, classpath)), "-d", classes, *sources,
        ], check=True)
        artifact = work / "wanzi-compat.jar"
        entries = {"META-INF/MANIFEST.MF": b"Manifest-Version: 1.0\r\n\r\n"}
        for directory in (classes, resources):
            for entry in sorted(directory.rglob("*")):
                if entry.is_file():
                    name = entry.relative_to(directory).as_posix()
                    if name in entries:
                        raise ValueError(f"duplicate jar entry: {name}")
                    entries[name] = entry.read_bytes()
        with ZipFile(artifact, "w") as jar:
            for name, contents in entries.items():
                jar.writestr(ZipInfo(name), contents)
        artifact.replace(args.output)
    print(f"{version}: compiled {len(sources)} Java sources to {args.output}")


if __name__ == "__main__":
    main()
