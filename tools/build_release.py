"""Build client and server release assets without bundling mod JARs."""

from collections import Counter
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import shutil
from urllib.parse import urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

if __package__:
    from .install_server import fetch_mods
    from .i18n_fallback import add_client_i18n_fallback
else:
    from install_server import fetch_mods
    from i18n_fallback import add_client_i18n_fallback


ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
CACHE = ROOT / ".release-cache"
SLUG = "modpack-neoforge-1.21.1"
NAME = "NeoForge 1.21.1 休闲生活服"
SERVER_PRESET = "world/datapacks/reterraforged-preset-1.21.1.zip"
# Shared files kept once under overrides/server/ and copied into the client .mrpack at build time.
CLIENT_SHARED_FROM_SERVER = (
    (SERVER_PRESET, f"datapacks/{Path(SERVER_PRESET).name}"),
    ("config/promaid-common.toml", "configureddefaults/config/promaid-common.toml"),
    ("kubejs/server_scripts/country_roads.js", "kubejs/server_scripts/country_roads.js"),
    ("kubejs/data", "kubejs/data"),
)
REQUIRED_OVERRIDES = {
    "client": ("configureddefaults/config/infiniterailways-common.toml",),
    "server": ("config/infiniterailways-common.toml", SERVER_PRESET, "config/DistantHorizons.toml",
               "kubejs/data/wanzi/recipe/matrix_enchanter.json",
               "kubejs/data/easymagic/tags/block/unaltered_enchanting_tables.json",
               "config/promaid-common.toml", "kubejs/server_scripts/country_roads.js"),
}
SIDE_NAMES = {"client": "仅客户端", "server": "仅服务端", "both": "双端"}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def release_version():
    ref_type = os.environ.get("GITHUB_REF_TYPE")
    tags = [] if ref_type else git("tag", "--points-at", "HEAD", "--list", "v*").splitlines()
    if ref_type == "tag":
        version = os.environ["GITHUB_REF_NAME"]
    elif tags:
        version = tags[0]
    else:
        version = git("show", "-s", "--format=%cd-%h", "--date=format:%Y%m%d", "HEAD")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", version):
        raise ValueError(f"Git version is not usable in an asset filename: {version!r}")
    return version


def add_override_tree(archive, source, prefix):
    if not source.exists() or source.is_symlink() or source.resolve() != source:
        raise ValueError(f"missing or symlinked override: {source.relative_to(ROOT)}")
    if source.is_file():
        if source.suffix.lower() == ".jar":
            raise ValueError(f"cannot include override {source.relative_to(ROOT)}")
        archive.write(source, prefix)
        return
    for path in sorted(source.rglob("*")):
        if path.is_symlink() or path.suffix.lower() == ".jar":
            raise ValueError(f"cannot include override {path.relative_to(ROOT)}")
        if path.is_file():
            archive.write(path, f"{prefix}/{path.relative_to(source).as_posix()}")


def add_overrides(archive, side, prefix):
    root = ROOT / "overrides" / side
    if not root.is_dir() or root.resolve() != root:
        raise ValueError(f"missing or symlinked overrides/{side}")
    add_override_tree(archive, root, prefix)


def check_required_overrides():
    for side, paths in REQUIRED_OVERRIDES.items():
        for relative in paths:
            source = Path("overrides") / side / relative
            error = f"expected a regular {side} override file: {source.as_posix()}"
            parent = ROOT
            try:
                for component in source.parts[:-1]:
                    parent /= component
                    if not stat.S_ISDIR(parent.lstat().st_mode):
                        raise ValueError(error)
                if not stat.S_ISREG((ROOT / source).lstat().st_mode):
                    raise ValueError(error)
            except FileNotFoundError as exc:
                raise ValueError(error) from exc


def add_client_translations(archive, root):
    if not root.is_dir() or root.resolve() != root.absolute():
        raise ValueError(f"missing or symlinked translation directory: {root}")
    languages = sorted(root.glob("assets/*/lang/zh_cn.json"))
    if not languages:
        raise ValueError(f"missing client translations in {root}")
    for path in [*languages, root / "CREDITS.md"]:
        relative = path.relative_to(root)
        if path.resolve() != path or not path.is_file():
            raise ValueError(f"missing or symlinked translation file: {relative}")
        if path.name == "CREDITS.md":
            name = "zh_cn-CREDITS.md"
            content = path.read_bytes()
        else:
            name = relative.as_posix()
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict) or any(not isinstance(value, str) for value in data.values()):
                raise ValueError(f"{relative}: expected a JSON object of string values")
            content = json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
        target = f"overrides/kubejs/{name}"
        if target in archive.namelist():
            raise ValueError(f"duplicate client resource: {target}")
        info = ZipInfo(target, (1980, 1, 1, 0, 0, 0))
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        archive.writestr(info, content, compress_type=ZIP_DEFLATED)


def make_index(entries, downloads, baseline, version):
    index = {
        "formatVersion": 1,
        "game": "minecraft",
        "versionId": version,
        "name": NAME,
        "dependencies": {key: baseline[key] for key in ("minecraft", "neoforge")},
        "files": [],
    }
    for entry in entries:
        if entry["source"] is None:
            continue
        path, side = entry["path"], entry["side"]
        url, hashes, size = downloads[side, path]
        index["files"].append({
            "path": path,
            "hashes": {name: hashes[name] for name in ("sha1", "sha512")},
            "env": {"client": "required", "server": "required" if side == "both" else "unsupported"},
            "downloads": [url],
            "fileSize": size,
        })
    return index


def self_hosted(entries):
    """Return (entry, asset name) for patched JARs served from this repo's releases."""
    return [(entry, Path(urlsplit(entry["source"]["url"]).path).name)
            for entry in entries
            if entry["source"] is not None and entry["source"].get("provider") == "github"]


def release_notes(entries, baseline, version, client_asset, server_asset):
    packs = [entry for entry in entries if not entry["path"].startswith("mods/")]
    jars = [entry for entry in entries if entry["path"].startswith("mods/")]
    counts = Counter(entry["side"] for entry in jars)
    manual = [entry for entry in entries if entry["source"] is None]
    manual_counts = Counter(entry["side"] for entry in jars if entry["source"] is None)
    lines = [
        f"# {NAME} {version}", "",
        f"Minecraft **{baseline['minecraft']}** · NeoForge **{baseline['neoforge']}** · Java **{baseline['java']}**", "",
        "| 安装端 | 锁定 JAR | 自动下载 | 手动安装 |", "| --- | ---: | ---: | ---: |",
    ]
    for side in ("client", "server"):
        total = counts[side] + counts["both"]
        missing = manual_counts[side] + manual_counts["both"]
        lines.append(f"| {'客户端' if side == 'client' else '服务端'} | {total} | {total - missing} | {missing} |")
    lines += ["", "新实例默认启用预设的资源包和 Complementary Unbound 光影。光影可在「视频设置 → 光影包」关闭。"
              "单人新建世界时，从「更多 → 数据包」拖入数据包。联机以服务器世界为准。", ""]
    lines += [f"- `{entry['path']}`（{entry['version']}）" for entry in packs]
    lines.append(f"- `datapacks/{Path(SERVER_PRESET).name}`（FTA 地形预设）")
    lines += ["", "补充汉化随客户端更新，单人和联机都能用。请先更新客户端，再升级服务端停止旧版汉化推送。"]
    lines += ["", "## 手动安装", ""]
    if not manual:
        lines.append("本版本无需手动补装锁定文件。")
    for entry in manual:
        path = entry["path"]
        lines.append(f"- `{path}`（{SIDE_NAMES[entry['side']]}，锁定清单没有自动下载来源）。取得匹配的文件后放入实例对应路径。SHA-256 `{entry['sha256']}`。")
    hosted = self_hosted(entries)
    if hosted:
        lines += ["", "## 随包发布的补丁版", ""]
        for entry, asset in hosted:
            if entry["source"].get("build_tool"):
                lines.append(f"- `{asset}`（{SIDE_NAMES[entry['side']]}）：整合包自有兼容模组，"
                             f"由 `{entry['source']['build_tool']}` 构建，安装时自动下载。")
                continue
            upstream = entry["source"].get("upstream", {})
            tool = entry["source"].get("patch_tool")
            origin = f"整合包补丁 `{tool}`" if tool else f"上游补丁提交 `{upstream.get('patch_commit', '?')}`"
            lines.append(f"- `{asset}`（{SIDE_NAMES[entry['side']]}）：{origin}，"
                         "导入 `.mrpack` 时启动器会自动下载，不用手动放。上游许可证全文：")
            license_path = ROOT / entry["source"]["license"]
            license_text = license_path.read_text(encoding="utf-8").strip()
            lines += ["", f"<details><summary>{license_path.stem}</summary>", "", "```text", license_text, "```", "", "</details>", ""]
    lines += [
        "", "## 安装客户端", "",
        f"1. 下载 `{client_asset}`，用支持 NeoForge 和 `.mrpack` 的启动器（如 Axolotl Launcher 或 Prism Launcher）导入。",
        "2. 使用 Java 21，补齐上文标注为客户端或双端的手动安装项后启动。部分启动器可能限制 CurseForge 下载链接。",
        "", "## 安装服务端", "",
        f"1. 安装 Python 3.8+ 和 Java 21，将 `{server_asset}` 解压到独立目录。",
        "2. 把服务端需要手动安装的 JAR 放进目标实例的 `mods/`。",
        "3. 在解压目录运行 `python3 -B install_server.py /path/to/server`。确认接受 Minecraft EULA 后可加 `--accept-eula`。已有对应版本 NeoForge 的实例可加 `--skip-neoforge`。",
        f"4. 首次启动前确认 `server.properties` 使用 `level-type=minecraft:normal`、`level-name=world` 和 `difficulty=normal`，并且 `{SERVER_PRESET}` 已就位。若新世界使用其他目录名，首次启动前将数据包放到该目录的 `datapacks/`。升级已有实例前先停服并备份。`--force` 会替换同名预置配置或数据包。",
        "5. 安装脚本会在目标实例的 `user_jvm_args.txt` 补上 `-Dcountryroads.scanThreads=3` 和 `-Dcountryroads.deferAll=true`，已有的行保留不动。前者限制 Country Roads 的扫描线程数，后者让铁路等后台加载的区块不必等道路规划就生成，道路随后补画。用自己的启动命令开服时，把这两项加进 Java 参数。",
        "6. 进入目标实例目录运行 `./run.sh`（Linux）或 `run.bat`（Windows）。", "",
        "测试安装可以加 `--allow-missing`，它仅允许缺少手动安装项。实际开服前请补齐，并从解压目录运行 `python3 -B verify_pack.py pack.lock.json server /path/to/server`。", "",
    ]
    return "\n".join(lines)


def build():
    check_required_overrides()
    sys.path.insert(0, str(ROOT))
    from verify_pack import BASELINE, load_lock

    lock = ROOT / "pack.lock.json"
    by_side = load_lock(lock)
    entries = sorted({(entry["side"], entry["path"]): entry
                      for side in by_side.values() for entry in side.values()}.values(),
                     key=lambda entry: (entry["path"], entry["side"]))
    version = release_version()
    client_asset = f"{SLUG}-{version}.mrpack"
    server_asset = f"{SLUG}-server-{version}.zip"
    notes_asset = "RELEASE_NOTES.md"
    CACHE.mkdir(exist_ok=True)
    # Before the first release the newly compiled JAR exists only in dist/.
    local = {entry["sha256"]: DIST / asset for entry, asset in self_hosted(entries)
             if entry["source"].get("build_tool") and (DIST / asset).is_file()}

    def artifact(entry):
        return local.get(entry["sha256"], CACHE / entry["sha256"].lower())

    downloads = fetch_mods(entries, artifact, strict_cache=True)
    computed = sum(entry["source"] is not None and "sha512" not in entry["source"] for entry in entries)
    print(f"Verified {len(downloads)} downloadable file(s) against SHA-256, "
          f"including {len(downloads) - computed} against a locked SHA-512.")
    index = make_index(sorted(by_side["client"].values(), key=lambda entry: entry["path"]),
                       downloads, BASELINE, version)
    DIST.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=DIST) as directory:
        staging = Path(directory)
        with ZipFile(staging / client_asset, "w", ZIP_DEFLATED) as archive:
            archive.writestr("modrinth.index.json", json.dumps(index, indent=2, ensure_ascii=False) + "\n")
            add_overrides(archive, "client", "overrides")
            add_client_translations(archive, ROOT / "translations" / "zh_cn")
            add_client_i18n_fallback(archive, ROOT / "translations" / "i18n_fallback")
            for source_rel, target_rel in CLIENT_SHARED_FROM_SERVER:
                add_override_tree(archive, ROOT / "overrides" / "server" / source_rel, f"overrides/{target_rel}")
        with ZipFile(staging / server_asset, "w", ZIP_DEFLATED) as archive:
            archive.write(ROOT / "tools" / "install_server.py", "install_server.py")
            archive.write(lock, "pack.lock.json")
            archive.write(ROOT / "verify_pack.py", "verify_pack.py")
            add_overrides(archive, "server", "overrides/server")
        (staging / notes_asset).write_text(
            release_notes(entries, BASELINE, version, client_asset, server_asset), encoding="utf-8")
        extra = []
        for entry, asset in self_hosted(entries):
            shutil.copyfile(artifact(entry), staging / asset)
            extra.append(asset)
        for name in (client_asset, server_asset, notes_asset, *dict.fromkeys(extra)):
            (staging / name).replace(DIST / name)
            print(f"dist/{name}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(build())
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(f"error: {exc}")
