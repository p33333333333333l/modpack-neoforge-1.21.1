import io
import json
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

from tools.i18n_fallback import FALLBACK_FILENAME, OVERRIDE_PATH, add_client_i18n_fallback


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "translations" / "i18n_fallback"
LANGUAGE = "assets/example/lang/zh_cn.json"


def build(source):
    output = io.BytesIO()
    with ZipFile(output, "w") as archive:
        add_client_i18n_fallback(archive, source)
    return output.getvalue()


class I18nFallbackTests(unittest.TestCase):
    def test_release_pack_is_reproducible_and_includes_credits(self):
        result = build(SOURCE)
        self.assertEqual(result, build(SOURCE))
        with ZipFile(io.BytesIO(result)) as client:
            self.assertEqual(client.namelist(), [f"overrides/resourcepacks/{FALLBACK_FILENAME}"])
            with ZipFile(io.BytesIO(client.read(OVERRIDE_PATH))) as pack:
                metadata = json.loads(pack.read("pack.mcmeta"))
                self.assertEqual(metadata["pack"]["pack_format"], 34)
                self.assertIn(b"CC BY-NC-SA 4.0", pack.read("CREDITS.md"))
                languages = pack.namelist()[2:]
                self.assertTrue(languages)
                fallback_keys = set()
                for name in languages:
                    self.assertRegex(name, r"^assets/[a-z0-9_.-]+/lang/zh_cn\.json$")
                    entries = json.loads(pack.read(name))
                    self.assertTrue(entries)
                    self.assertTrue(all(not key.startswith("_") for key in entries))
                    self.assertFalse(fallback_keys & entries.keys(), name)
                    fallback_keys.update(entries)
                for root in (ROOT / "translations/zh_cn", ROOT / "overrides/client/kubejs"):
                    for path in root.glob("assets/*/lang/zh_cn.json"):
                        self.assertFalse(fallback_keys & json.loads(path.read_bytes()).keys(), path)

    def test_pack_contains_playable_missing_translations(self):
        with ZipFile(io.BytesIO(build(SOURCE))) as client:
            with ZipFile(io.BytesIO(client.read(OVERRIDE_PATH))) as pack:
                stoneworks = json.loads(pack.read("assets/stoneworks/lang/zh_cn.json"))
                chimes = json.loads(pack.read("assets/chimes/lang/zh_cn.json"))
                self.assertEqual(stoneworks["block.stoneworks.andesite_bricks"], "安山岩砖")
                self.assertEqual(chimes["block.chimes.amethyst_chimes"], "紫水晶风铃")

    def test_rejects_wrong_language_type(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "CREDITS.md").write_text("Example credit", encoding="utf-8")
            path = root / LANGUAGE
            path.parent.mkdir(parents=True)
            path.write_text('{"example": false}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "expected a nonempty JSON object of string values"):
                build(root)

    def test_rejects_symlinked_language_file(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "CREDITS.md").write_text("Example credit", encoding="utf-8")
            path = root / LANGUAGE
            path.parent.mkdir(parents=True)
            destination = root / "real.json"
            destination.write_text('{"example": "测试"}', encoding="utf-8")
            path.symlink_to(destination)
            with self.assertRaisesRegex(ValueError, "missing or symlinked I18n fallback file"):
                build(root)

    def test_rejects_existing_archive_entry(self):
        with ZipFile(io.BytesIO(), "w") as client:
            client.writestr(OVERRIDE_PATH, b"existing")
            with self.assertRaisesRegex(ValueError, "duplicate client resource"):
                add_client_i18n_fallback(client, SOURCE)
            self.assertEqual(client.read(OVERRIDE_PATH), b"existing")

    def test_i18n_defaults_keep_updater_enabled(self):
        config = ROOT / "overrides/client/configureddefaults/config/i18nupdatemod.json"
        self.assertEqual(json.loads(config.read_bytes()), {
            "cacheTtlHours": 24,
            "excludeMods": [],
            "onlyWhenChineseSystem": False,
        })


if __name__ == "__main__":
    unittest.main()
