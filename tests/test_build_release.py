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
from tools.install_server import GITHUB_PREFIX
from verify_pack import BASELINE


class TranslationPackTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name).resolve()
        self.source = root / "zh_cn"
        self.client = root / "client.mrpack"
        self.lang = self.source / "assets" / "example" / "lang" / "zh_cn.json"
        self.lang.parent.mkdir(parents=True)
        self.credits = self.source / "CREDITS.md"
        self.credits.write_text("译文署名", encoding="utf-8")
        (self.source / "assets" / ".gitkeep").touch()

    def build_client(self):
        with ZipFile(self.client, "w", ZIP_DEFLATED) as archive:
            build_release.add_client_translations(archive, self.source)

    def test_deterministic_archive_and_canonical_json(self):
        self.lang.write_text('{\n  "z": "末尾", "a": "开头"\n}\n', encoding="utf-8")
        self.build_client()
        before = self.client.read_bytes()
        self.lang.write_text('{"a":"开头","z":"末尾"}', encoding="utf-8")
        os.utime(self.lang, (1700000000, 1700000000))
        self.lang.chmod(0o600)
        self.build_client()
        self.assertEqual(before, self.client.read_bytes())
        with ZipFile(self.client) as archive:
            lang = "overrides/kubejs/assets/example/lang/zh_cn.json"
            self.assertEqual(archive.namelist(), [lang, "overrides/kubejs/zh_cn-CREDITS.md"])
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
                    self.build_client()

    def test_translation_symlink_is_rejected(self):
        self.lang.symlink_to(self.credits)
        with self.assertRaisesRegex(ValueError, "symlinked translation file"):
            self.build_client()

    def test_missing_translations_or_credits_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "missing client translations"):
            self.build_client()
        self.lang.write_text('{"a":"测试"}', encoding="utf-8")
        self.credits.unlink()
        with self.assertRaisesRegex(ValueError, "CREDITS.md"):
            self.build_client()

    def test_release_uses_local_git_tag_when_env_unset(self):
        env = {k: v for k, v in os.environ.items() if k not in ("GITHUB_REF_TYPE", "GITHUB_REF_NAME")}
        with patch.dict(os.environ, env, clear=True), \
                patch.object(build_release, "git", return_value="v1.2.3"):
            self.assertEqual(build_release.release_version(), "v1.2.3")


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
            for relative in ("overrides", "translations/zh_cn", "translations/i18n_fallback"):
                shutil.copytree(repo / relative, root / relative, symlinks=True)
            scripts = ("tools/install_server.py", "verify_pack.py")
            for relative in scripts:
                (root / relative).parent.mkdir(exist_ok=True)
                shutil.copyfile(repo / relative, root / relative)
            license_path = "licenses/offline-test.txt"
            (root / license_path).parent.mkdir()
            (root / license_path).write_text("Fixture license", encoding="utf-8")

            patched_url = f"https://github.com{GITHUB_PREFIX}latest/patched.jar"
            dist.mkdir()
            fixtures = (
                ("both", "mods/shared.jar", {"provider": "github", "url": f"https://github.com{GITHUB_PREFIX}latest/shared.jar",
                                             "build_tool": "tools/wanzi_compat/build.py"}),
                ("client", "mods/patched.jar", {"provider": "github", "url": patched_url, "license": license_path}),
                ("server", "mods/server.jar", {"provider": "modrinth", "url": "https://cdn.modrinth.com/server.jar"}),
                ("client", "mods/manual.jar", None),
            )
            entries = []
            for side, path, source in fixtures:
                content = path.encode("utf-8")
                digest = hashlib.sha256(content).hexdigest()
                entries.append({"side": side, "path": path, "version": "1", "sha256": digest, "source": source})
                if source and source.get("build_tool"):
                    (dist / Path(path).name).write_bytes(content)
                elif source is not None:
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
                for config in (client_dh, server.read("overrides/server/config/DistantHorizons.toml").decode()):
                    dh = ConfigParser()
                    dh.read_string("[root]\n" + config)
                    self.assertEqual(dh["common.worldGenerator"]["generatorPlan"], '"CHUNKS_ONLY"')
                    self.assertEqual(dh["common.worldGenerator"]["chunkGeneratorMode"], '"PRE_EXISTING_ONLY"')
                for name in server.namelist():
                    if name.startswith("overrides/server/kubejs/data/"):
                        self.assertEqual(client.read(name.replace("overrides/server/", "overrides/")), server.read(name))
                self.assertEqual(client.read(f"overrides/datapacks/{preset}"),
                                 server.read(f"overrides/server/world/datapacks/{preset}"))
                self.assertEqual(client.read("overrides/configureddefaults/config/promaid-common.toml"),
                                 server.read("overrides/server/config/promaid-common.toml"))
                for shared in (
                    "kubejs/server_scripts/country_roads.js",
                    "kubejs/data/wanzi/recipe/matrix_enchanter.json",
                    "kubejs/data/easymagic/tags/block/unaltered_enchanting_tables.json",
                ):
                    self.assertEqual(client.read(f"overrides/{shared}"), server.read(f"overrides/server/{shared}"))
                self.assertNotIn("server-resource-pack.json", server.namelist())
                self.assertFalse(any(name.endswith("/lang/zh_cn.json") for name in server.namelist()))
                source = root / "translations/zh_cn"
                self.assertIn("overrides/kubejs/assets/infiniterailways/lang/zh_cn.json", client.namelist())
                for path in source.glob("assets/*/lang/zh_cn.json"):
                    target = f"overrides/kubejs/{path.relative_to(source).as_posix()}"
                    self.assertEqual(json.loads(client.read(target)), json.loads(path.read_bytes()))
                self.assertEqual(client.read("overrides/kubejs/zh_cn-CREDITS.md"), (source / "CREDITS.md").read_bytes())
                self.assertIn("overrides/kubejs/assets/minecraft/lang/zh_cn.json", client.namelist())
                # An existing packmenu/resources directory suppresses extraction of the built-in menu.
                self.assertFalse(any("/packmenu/resources/" in name for name in client.namelist()))
                menu = client.read("overrides/configureddefaults/config/packmenu.cfg").decode()
                self.assertIn('B:"Draw Panorama"=true', menu)
                self.assertIn('B:"Enable Logo"=false', menu)
                for path in ("configureddefaults/config/heracles/tutorial.html", "kubejs/assets/packmenu/texts/supporters.txt"):
                    self.assertEqual(client.read(f"overrides/{path}"), (root / "overrides/client" / path).read_bytes())
                fallback = "Wanzi-I18n-Fallback-1.21.1.zip"
                self.assertIn(f"overrides/resourcepacks/{fallback}", client.namelist())
                self.assertNotIn(f"overrides/server/resourcepacks/{fallback}", server.namelist())
                options = client.read("overrides/configureddefaults/options.txt").decode().splitlines()
                packs = json.loads(next(line.split(":", 1)[1] for line in options if line.startswith("resourcePacks:")))
                self.assertEqual(packs[0], f"file/{fallback}")

            self.assertEqual(set(path.name for path in dist.iterdir()), {
                client_asset, server_asset, "RELEASE_NOTES.md", "patched.jar", "shared.jar",
            })
            self.assertEqual((dist / "patched.jar").read_bytes(), b"mods/patched.jar")
            notes = (dist / "RELEASE_NOTES.md").read_text(encoding="utf-8")
            for text in (client_asset, server_asset, "补充汉化随客户端更新", "mods/manual.jar", "Fixture license"):
                self.assertIn(text, notes)
            self.assertNotIn("-zh_cn-", notes)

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
            with patch.object(build_release, "ROOT", root):
                notes = build_release.release_notes(entries, baseline, "v1", "c.mrpack", "s.zip")
            self.assertIn("<summary>Custom-Apache-2.0</summary>", notes)
            self.assertIn("Apache License", notes)
            self.assertIn("上游补丁提交 `deadbeef`", notes)
            entries[0]["source"]["patch_tool"] = "tools/PatchReiTags.java"
            del entries[0]["source"]["upstream"]["patch_commit"]
            with patch.object(build_release, "ROOT", root):
                notes = build_release.release_notes(entries, baseline, "v1", "c.mrpack", "s.zip")
            self.assertIn("整合包补丁 `tools/PatchReiTags.java`", notes)
            self.assertNotIn("上游补丁提交", notes)


if __name__ == "__main__":
    unittest.main()
