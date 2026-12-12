from configparser import ConfigParser
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZIP_DEFLATED, ZipFile

from tools import build_release
from verify_pack import BASELINE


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
    CLIENT_RAILWAY = "overrides/client/configureddefaults/config/infiniterailways-common.toml"
    SERVER_RAILWAY = "overrides/server/config/infiniterailways-common.toml"

    def test_required_preset_cannot_be_a_directory(self):
        with TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            for relative in (self.CLIENT_RAILWAY, self.SERVER_RAILWAY):
                source = root / relative
                source.parent.mkdir(parents=True)
                source.touch()
            (root / "overrides/server" / build_release.SERVER_PRESET).mkdir(parents=True)
            with patch.object(build_release, "ROOT", root), \
                    patch.object(build_release, "fetch_mods") as fetch:
                with self.assertRaisesRegex(ValueError, "regular server override file: .*reterraforged"):
                    build_release.build()
                fetch.assert_not_called()

    def test_invalid_railway_override_fails_before_fetch(self):
        for relative in (self.CLIENT_RAILWAY, self.SERVER_RAILWAY):
            for invalid in ("missing", "missing parent", "directory", "file link", "parent link"):
                with self.subTest(path=relative, invalid=invalid), TemporaryDirectory() as directory:
                    root = Path(directory).resolve()
                    for required in (self.CLIENT_RAILWAY, self.SERVER_RAILWAY):
                        source = root / required
                        source.parent.mkdir(parents=True)
                        source.touch()
                    source = root / relative
                    source.unlink()
                    if invalid == "missing parent":
                        source.parent.rmdir()
                    elif invalid == "directory":
                        source.mkdir()
                    elif invalid == "file link":
                        target = root / "railway.toml"
                        target.touch()
                        source.symlink_to(target)
                    elif invalid == "parent link":
                        target = root / "other-config"
                        source.parent.rename(target)
                        (target / source.name).touch()
                        source.parent.symlink_to(target, target_is_directory=True)
                    with patch.object(build_release, "ROOT", root), \
                            patch.object(build_release, "fetch_mods") as fetch:
                        with self.assertRaisesRegex(ValueError, re.escape(relative)):
                            build_release.build()
                        fetch.assert_not_called()

    def test_offline_build_packages_side_specific_presets_and_release_assets(self):
        repo = build_release.ROOT
        with TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            cache, dist = root / ".release-cache", root / "dist"
            cache.mkdir()
            for relative in ("overrides", "translations/zh_cn"):
                shutil.copytree(repo / relative, root / relative, symlinks=True)
            scripts = ("tools/install_server.py", "verify_pack.py")
            for relative in scripts:
                (root / relative).parent.mkdir(exist_ok=True)
                shutil.copyfile(repo / relative, root / relative)
            license_path = "licenses/offline-test.txt"
            (root / license_path).parent.mkdir()
            (root / license_path).write_text("Fixture license", encoding="utf-8")

            patched_url = f"https://github.com{build_release.GITHUB_PREFIX}latest/patched.jar"
            fixtures = (
                ("both", "mods/shared.jar", {"provider": "modrinth", "url": "https://cdn.modrinth.com/shared.jar"}),
                ("client", "mods/patched.jar", {"provider": "github", "url": patched_url, "license": license_path}),
                ("server", "mods/server.jar", {"provider": "modrinth", "url": "https://cdn.modrinth.com/server.jar"}),
                ("client", "mods/manual.jar", None),
            )
            entries = []
            for side, path, source in fixtures:
                content = path.encode("utf-8")
                digest = hashlib.sha256(content).hexdigest()
                entries.append({"side": side, "path": path, "version": "1", "sha256": digest, "source": source})
                if source is not None:
                    (cache / digest).write_bytes(content)
            lock = json.dumps({**BASELINE, "files": entries}).encode("utf-8")
            (root / "pack.lock.json").write_bytes(lock)

            with patch.multiple(build_release, ROOT=root, CACHE=cache, DIST=dist), \
                    patch.object(build_release.sys, "path", list(build_release.sys.path)), \
                    patch.dict(os.environ, GITHUB_REF_TYPE="tag", GITHUB_REF_NAME="v1"), \
                    patch("tools.install_server.download", side_effect=AssertionError("offline build attempted a download")):
                self.assertEqual(build_release.build(), 0)

            client_asset = f"{build_release.SLUG}-v1.mrpack"
            server_asset = f"{build_release.SLUG}-server-v1.zip"
            preset = "reterraforged-preset-1.21.1.zip"
            with ZipFile(dist / client_asset) as client, ZipFile(dist / server_asset) as server:
                for archive in (client, server):
                    names = archive.namelist()
                    self.assertEqual(len(names), len(set(names)))
                    self.assertFalse(any(name.lower().endswith(".jar") for name in names))
                    self.assertIsNone(archive.testzip())

                index = json.loads(client.read("modrinth.index.json"))
                self.assertEqual(index["versionId"], "v1")
                self.assertEqual([entry["path"] for entry in index["files"]], ["mods/patched.jar", "mods/shared.jar"])
                self.assertEqual([entry["env"] for entry in index["files"]], [
                    {"client": "required", "server": "unsupported"},
                    {"client": "required", "server": "required"},
                ])
                self.assertEqual(server.read("pack.lock.json"), lock)
                for relative in scripts:
                    self.assertEqual(server.read(Path(relative).name), (root / relative).read_bytes())

                client_rail = "overrides/configureddefaults/config/infiniterailways-common.toml"
                self.assertEqual([name for name in client.namelist() if name.endswith("infiniterailways-common.toml")],
                                 [client_rail])
                self.assertEqual([name for name in server.namelist() if name.endswith("infiniterailways-common.toml")],
                                 [self.SERVER_RAILWAY])
                for archive, name, threads in ((client, client_rail, 0), (server, self.SERVER_RAILWAY, 4)):
                    railway = ConfigParser()
                    railway.read_string(archive.read(name).decode("utf-8"))
                    self.assertEqual(railway.getint("Performance", "backgroundThreads"), threads)
                    self.assertFalse(railway.getboolean("Performance", "avoidStructures"))
                    self.assertEqual(railway.getint("Scanning", "precomputeRadius"), 8000)
                    self.assertEqual(railway.getint("Scanning", "rescanDistance"), 4000)
                    self.assertFalse(railway.getboolean("Network", "useMainLines"))
                    self.assertEqual(railway.getint("Network", "maxConnectDist"), 4000)

                client_dh = client.read("overrides/configureddefaults/config/DistantHorizons.toml").decode("utf-8")
                self.assertNotRegex(client_dh, r"(?m)^\s*numberOfThreads\s*=")
                self.assertRegex(client_dh, r"(?m)^\s*quickEnableRendering\s*=\s*false$")
                self.assertEqual(client.read(f"overrides/datapacks/{preset}"),
                                 server.read(f"overrides/server/world/datapacks/{preset}"))
                self.assertEqual(client.read("overrides/configureddefaults/config/promaid-common.toml"),
                                 server.read("overrides/server/config/promaid-common.toml"))
                translation = json.loads(server.read("server-resource-pack.json"))

            translation_asset = translation["asset"]
            self.assertEqual(set(path.name for path in dist.iterdir()), {
                client_asset, server_asset, translation_asset, "RELEASE_NOTES.md", "patched.jar",
            })
            self.assertEqual((dist / "patched.jar").read_bytes(), b"mods/patched.jar")
            notes = (dist / "RELEASE_NOTES.md").read_text(encoding="utf-8")
            for text in (client_asset, server_asset, translation_asset, "mods/manual.jar", "Fixture license"):
                self.assertIn(text, notes)
            translation_zip = dist / translation_asset
            sha1 = hashlib.sha1(translation_zip.read_bytes()).hexdigest()
            self.assertEqual(translation["sha1"], sha1)
            self.assertEqual(translation_asset, f"{build_release.SLUG}-zh_cn-{sha1[:12]}.zip")
            self.assertEqual(translation["url"], f"https://github.com{build_release.GITHUB_PREFIX}v1/{translation_asset}")
            with ZipFile(translation_zip) as archive:
                self.assertIsNone(archive.testzip())
                self.assertIn("assets/infiniterailways/lang/zh_cn.json", archive.namelist())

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
