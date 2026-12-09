"""Check the shader option translation against a shader pack's en_US.lang.

Iris lets Minecraft's own language table win over a shader pack's lang files,
so translations shipped in kubejs/assets/minecraft/lang/zh_cn.json show up in
the shader settings without touching the shader pack zip.

Usage: python3 tools/shader_lang.py <shaderpack.zip> [zh_cn.json]
Exit 1 if keys are missing or extra, or formatting codes differ.
"""

import json
import re
import sys
import zipfile
from pathlib import Path

DEFAULT_JSON = Path(__file__).resolve().parent.parent / "overrides/client/kubejs/assets/minecraft/lang/zh_cn.json"
CODE = re.compile(r"§.")


def read_lang(zip_path):
    with zipfile.ZipFile(zip_path) as z:
        text = z.read("shaders/lang/en_US.lang").decode("utf-8")
    out = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        out[key.strip()] = value
    return out


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    en = read_lang(sys.argv[1])
    zh_path = Path(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_JSON
    zh = json.loads(zh_path.read_text(encoding="utf-8"))
    missing = [k for k in en if k not in zh]
    extra = [k for k in zh if k not in en]
    codes = [k for k in en if k in zh and sorted(CODE.findall(en[k])) != sorted(CODE.findall(zh[k]))]
    untranslated = [k for k in en if zh.get(k) == en[k] and re.search(r"[A-Za-z]{4,}", en[k])]
    print(f"en_US keys {len(en)}, zh_cn keys {len(zh)}")
    for name, items in (("missing", missing), ("extra", extra), ("format codes differ", codes), ("same as English", untranslated)):
        print(f"{name}: {len(items)}")
        for k in items[:20]:
            print("  ", k)
    sys.exit(1 if missing or extra or codes else 0)


if __name__ == "__main__":
    main()
