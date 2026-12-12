"""Package the client-only offline Simplified Chinese resource pack."""

import io
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile, ZipInfo


FALLBACK_FILENAME = "Wanzi-I18n-Fallback-1.21.1.zip"
OVERRIDE_PATH = f"overrides/resourcepacks/{FALLBACK_FILENAME}"
PACK_METADATA = {"pack": {"pack_format": 34, "description": "丸子星 · 离线补充汉化"}}
LANGUAGE_PATH = re.compile(r"assets/[a-z0-9_.-]+/lang/zh_cn\.json")


def _read_regular_file(root, path):
    if not path.is_file() or path.resolve() != path:
        raise ValueError(f"missing or symlinked I18n fallback file: {path.relative_to(root)}")
    return path.read_bytes()


def _write_entry(archive, name, content, compression=ZIP_DEFLATED):
    info = ZipInfo(name, (1980, 1, 1, 0, 0, 0))
    info.create_system = 3
    info.external_attr = 0o100644 << 16
    archive.writestr(info, content, compress_type=compression)


def _json_bytes(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def add_client_i18n_fallback(archive, source):
    """Add a reproducible resource-pack ZIP to the .mrpack client's overrides."""
    root = Path(source).absolute()
    if not root.is_dir() or root.resolve() != root:
        raise ValueError(f"missing or symlinked I18n fallback directory: {root}")
    if OVERRIDE_PATH in archive.namelist():
        raise ValueError(f"duplicate client resource: {OVERRIDE_PATH}")

    assets = root / "assets"
    if not assets.is_dir() or assets.resolve() != assets:
        raise ValueError(f"missing or symlinked I18n fallback assets: {assets}")
    languages = sorted(assets.glob("*/lang/zh_cn.json"))
    if not languages:
        raise ValueError(f"missing I18n fallback translations in {assets}")

    credits = _read_regular_file(root, root / "CREDITS.md")
    output = io.BytesIO()
    with ZipFile(output, "w") as resource_pack:
        _write_entry(resource_pack, "pack.mcmeta", _json_bytes(PACK_METADATA))
        _write_entry(resource_pack, "CREDITS.md", credits)
        for path in languages:
            name = path.relative_to(root).as_posix()
            if LANGUAGE_PATH.fullmatch(name) is None:
                raise ValueError(f"invalid I18n fallback resource path: {name}")
            data = json.loads(_read_regular_file(root, path))
            if not isinstance(data, dict) or not data or any(not isinstance(value, str) for value in data.values()):
                raise ValueError(f"{name}: expected a nonempty JSON object of string values")
            _write_entry(resource_pack, name, _json_bytes(data))
    _write_entry(archive, OVERRIDE_PATH, output.getvalue(), compression=ZIP_STORED)
