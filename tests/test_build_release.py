import hashlib
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZIP_DEFLATED, ZipFile

from tools import build_release


class TranslationPackTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name).resolve()
        self.source = root / "zh_cn"
        self.staging = root / "dist"
        self.staging.mkdir()
        self.lang = self.source / "assets" / "example" / "lang" / "zh_cn.json"
        self.lang.parent.mkdir(parents=True)
        self.meta = self.source / "pack.mcmeta"
        self.meta.write_text('{"pack":{"pack_format":34,"description":"整合包补充汉化"}}', encoding="utf-8")
        (self.source / "assets" / ".gitkeep").touch()

    def test_deterministic_archive_and_canonical_json(self):
        self.lang.write_text('{\n  "z": "末尾", "a": "开头"\n}\n', encoding="utf-8")
        with patch.dict(os.environ, {"GITHUB_REF_TYPE": "branch", "GITHUB_REF_NAME": "main"}):
            first = build_release.build_translation_pack(self.source, self.staging)
        archive_path = self.staging / first["asset"]
        before = archive_path.read_bytes()
        self.lang.write_text('{"a":"开头","z":"末尾"}', encoding="utf-8")
        self.meta.write_text('{\n"pack": {"description": "整合包补充汉化", "pack_format": 34}}', encoding="utf-8")
        os.utime(self.lang, (1700000000, 1700000000))
        self.lang.chmod(0o600)
        with patch.dict(os.environ, {"GITHUB_REF_TYPE": "tag", "GITHUB_REF_NAME": "v1.2.3"}):
            second = build_release.build_translation_pack(self.source, self.staging)
        self.assertEqual(first["asset"], second["asset"])
        self.assertEqual(first["sha1"], second["sha1"])
        self.assertEqual(first["sha1"], hashlib.sha1(before).hexdigest())
        self.assertEqual(first["asset"], f"modpack-neoforge-1.21.1-zh_cn-{first['sha1'][:12]}.zip")
        self.assertEqual(first["url"], "https://github.com/p33333333333333l/modpack-neoforge-1.21.1/"
                                      f"releases/download/latest/{first['asset']}")
        self.assertEqual(second["url"], first["url"].replace("/latest/", "/v1.2.3/"))
        self.assertEqual(before, archive_path.read_bytes())
        with ZipFile(archive_path) as archive:
            lang = "assets/example/lang/zh_cn.json"
            self.assertEqual(archive.namelist(), [lang, "pack.mcmeta"])
            self.assertEqual(archive.read(lang), '{"a":"开头","z":"末尾"}'.encode("utf-8"))
            for entry in archive.infolist():
                self.assertEqual(entry.date_time, (1980, 1, 1, 0, 0, 0))
                self.assertEqual(entry.external_attr >> 16, 0o100644)
                self.assertEqual(entry.compress_type, ZIP_DEFLATED)

    def test_invalid_language_json(self):
        for content in ('{"invalid": 123}', '["string"]'):
            with self.subTest(content=content):
                self.lang.write_text(content, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "zh_cn.json: expected a JSON object of string values"):
                    build_release.build_translation_pack(self.source, self.staging)

    def test_translation_symlink_is_rejected(self):
        self.lang.symlink_to(self.meta)
        with self.assertRaisesRegex(ValueError, "symlink in translation pack"):
            build_release.build_translation_pack(self.source, self.staging)


if __name__ == "__main__":
    unittest.main()
