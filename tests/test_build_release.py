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

    def test_translation_pack_uses_local_git_tag_when_env_unset(self):
        self.lang.write_text('{"a":"测试"}', encoding="utf-8")
        env = {k: v for k, v in os.environ.items() if k not in ("GITHUB_REF_TYPE", "GITHUB_REF_NAME")}
        with patch.dict(os.environ, env, clear=True), \
                patch.object(build_release, "git", return_value="v1.2.3"):
            version, tag = build_release.release_version()
            pack = build_release.build_translation_pack(self.source, self.staging)
        self.assertEqual((version, tag), ("v1.2.3", "v1.2.3"))
        self.assertIn("/releases/download/v1.2.3/", pack["url"])


class BuildReleaseTests(unittest.TestCase):
    def test_required_preset_cannot_be_a_directory(self):
        with TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            (root / "overrides/server" / build_release.SERVER_PRESET).mkdir(parents=True)
            with patch.object(build_release, "ROOT", root), \
                    patch.object(build_release, "release_version", return_value=("v1", "v1")), \
                    patch("verify_pack.load_lock", return_value={}), \
                    patch.object(build_release, "fetch_mods") as fetch, \
                    patch.object(build_release.sys, "path", list(build_release.sys.path)):
                with self.assertRaisesRegex(ValueError, "regular server override file: .*reterraforged"):
                    build_release.build()
                fetch.assert_not_called()

    def test_make_index_sets_env_and_skips_null_source(self):
        entries = [
            {"side": "both", "path": "mods/both.jar", "source": {"provider": "modrinth"}},
            {"side": "client", "path": "mods/client.jar", "source": {"provider": "modrinth"}},
            {"side": "client", "path": "mods/manual.jar", "source": None},
        ]
        downloads = {
            ("both", "mods/both.jar"): ("https://cdn.modrinth.com/both.jar", {"sha1": "a" * 40, "sha512": "b" * 128}, 10),
            ("client", "mods/client.jar"): ("https://cdn.modrinth.com/client.jar", {"sha1": "c" * 40, "sha512": "d" * 128}, 20),
        }
        index = build_release.make_index(entries, downloads, {"minecraft": "1.21.1", "neoforge": "21.1.268"}, "v1")
        self.assertEqual([f["path"] for f in index["files"]], ["mods/both.jar", "mods/client.jar"])
        self.assertEqual(index["files"][0]["env"], {"client": "required", "server": "required"})
        self.assertEqual(index["files"][1]["env"], {"client": "required", "server": "unsupported"})
        self.assertEqual(index["files"][0]["fileSize"], 10)

    def test_add_override_tree_packages_files_and_rejects_jars_and_symlinks(self):
        with TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            overrides = root / "overrides" / "server"
            (overrides / "config").mkdir(parents=True)
            cfg = overrides / "config" / "a.toml"
            cfg.write_text("k = 1\n", encoding="utf-8")
            archive_path = root / "out.zip"
            with patch.object(build_release, "ROOT", root):
                with ZipFile(archive_path, "w", ZIP_DEFLATED) as archive:
                    build_release.add_override_tree(archive, cfg, "overrides/configureddefaults/config/a.toml")
                    build_release.add_override_tree(archive, overrides / "config", "overrides/config")
                with ZipFile(archive_path) as archive:
                    self.assertEqual(sorted(archive.namelist()), [
                        "overrides/config/a.toml",
                        "overrides/configureddefaults/config/a.toml",
                    ])

                jar = overrides / "config" / "bad.jar"
                jar.write_bytes(b"jar")
                with ZipFile(archive_path, "w", ZIP_DEFLATED) as archive:
                    with self.assertRaisesRegex(ValueError, "cannot include override"):
                        build_release.add_override_tree(archive, overrides / "config", "overrides/config")
                jar.unlink()

                link = overrides / "config" / "link.toml"
                link.symlink_to(cfg)
                with ZipFile(archive_path, "w", ZIP_DEFLATED) as archive:
                    with self.assertRaisesRegex(ValueError, "cannot include override"):
                        build_release.add_override_tree(archive, overrides / "config", "overrides/config")

    def test_release_notes_uses_license_filename_stem(self):
        with TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            lic = root / "licenses" / "Custom-Apache-2.0.txt"
            lic.parent.mkdir(parents=True)
            lic.write_text("Apache License", encoding="utf-8")
            entries = [{
                "side": "client",
                "path": "mods/patched.jar",
                "version": "1.0",
                "sha256": "0" * 64,
                "source": {
                    "provider": "github",
                    "url": "https://github.com/p33333333333333l/modpack-neoforge-1.21.1/releases/download/latest/patched-1.jar",
                    "upstream": {"patch_commit": "deadbeef"},
                    "license": "licenses/Custom-Apache-2.0.txt",
                },
            }]
            baseline = {"minecraft": "1.21.1", "neoforge": "21.1.268", "java": 21}
            pack = {"asset": "zh_cn.zip", "sha1": "a" * 40, "url": "https://example.com/zh_cn.zip"}
            with patch.object(build_release, "ROOT", root):
                notes = build_release.release_notes(entries, baseline, "v1", "c.mrpack", "s.zip", pack)
            self.assertIn("<summary>Custom-Apache-2.0</summary>", notes)
            self.assertIn("Apache License", notes)


if __name__ == "__main__":
    unittest.main()
