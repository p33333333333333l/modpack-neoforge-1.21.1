import hashlib
import io
import json
import tempfile
from argparse import Namespace
from pathlib import Path
import unittest
from unittest.mock import patch

from tools import install_server


class InstallServerTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name).resolve()
        self.instance = root / "instance"
        self.bundle = root / "bundle"
        self.override = self.bundle / "overrides" / "server" / "config" / "preset.toml"
        self.override.parent.mkdir(parents=True)
        self.override.write_bytes(b"bundled preset")
        self.target = self.instance / "config" / "preset.toml"
        bundle = patch.object(install_server, "BUNDLE", self.bundle)
        bundle.start()
        self.addCleanup(bundle.stop)

    def test_neoforge_uses_pinned_digest(self):
        with patch.object(install_server, "download") as download, \
                patch.object(install_server.subprocess, "run") as java:
            install_server.install_neoforge(self.instance, "21.1.268")
        url, target, hashes = download.call_args.args
        self.assertEqual(url, "https://maven.neoforged.net/releases/net/neoforged/neoforge/"
                              "21.1.268/neoforge-21.1.268-installer.jar")
        self.assertEqual(hashes, {
            "sha256": "6e9da1f350ab34b303ebdec2d446389bd176632d84b61f7ba52eb5a80086c8ff",
        })
        java.assert_called_once_with(["java", "-jar", str(target), "--installServer"],
                                     cwd=self.instance, check=True)

    def test_corrupt_installer_is_never_executed(self):
        class Response(io.BytesIO):
            def geturl(self):
                return "https://maven.neoforged.net/"

        with patch.object(install_server, "urlopen", return_value=Response(b"corrupt")), \
                patch.object(install_server.subprocess, "run") as java:
            with self.assertRaisesRegex(ValueError, "SHA256 mismatch"):
                install_server.install_neoforge(self.instance, "21.1.268")
            java.assert_not_called()

    def test_unpinned_version_stops_before_download(self):
        with patch.object(install_server, "download") as download, \
                patch.object(install_server.subprocess, "run") as java:
            with self.assertRaisesRegex(ValueError, "no pinned NeoForge installer"):
                install_server.install_neoforge(self.instance, "21.1.999")
            download.assert_not_called()
            java.assert_not_called()

    def test_partial_override_copy_preserves_old_file(self):
        self.target.parent.mkdir(parents=True)
        self.target.write_bytes(b"local preset")
        files = install_server.plan_overrides(self.instance)

        def fail_after_writing(source, output):
            output.write(source.read(4))
            raise OSError("disk full")

        with patch.object(install_server.shutil, "copyfileobj", side_effect=fail_after_writing):
            with self.assertRaisesRegex(OSError, "disk full"):
                install_server.apply_overrides(self.instance, files, force=True)
        self.assertEqual(self.target.read_bytes(), b"local preset")
        self.assertEqual(list(self.target.parent.iterdir()), [self.target])

        install_server.apply_overrides(self.instance, files, force=True)
        self.assertEqual(self.target.read_bytes(), b"bundled preset")

    def assert_install_stops_before_writes(self, message, *, force, accept_eula=False):
        args = Namespace(target=self.instance, skip_neoforge=False, force=force,
                         allow_missing=False, accept_eula=accept_eula)
        expected = {"mods/locked.jar": {}}
        with patch("verify_pack.load_lock", return_value={"server": expected}), \
                patch.object(install_server, "install_neoforge") as neoforge, \
                patch.object(install_server, "fetch_mods") as fetch:
            with self.assertRaisesRegex(ValueError, message):
                install_server.install(args)
            neoforge.assert_not_called()
            fetch.assert_not_called()

    def test_extra_jar_stops_before_installation(self):
        mods = self.instance / "mods"
        mods.mkdir(parents=True)
        (mods / "extra.JAR").write_bytes(b"untracked")
        self.assert_install_stops_before_writes(r"extra: mods/extra\.JAR", force=True)

    def test_override_directory_in_place_of_file_stops_before_installation(self):
        self.target.mkdir(parents=True)
        for force in (False, True):
            with self.subTest(force=force):
                self.assert_install_stops_before_writes("expected a regular file", force=force)
                self.assertFalse((self.instance / "mods").exists())

    def test_override_parent_file_stops_before_installation(self):
        self.instance.mkdir()
        self.target.parent.write_bytes(b"local file")
        self.assert_install_stops_before_writes("expected an override directory", force=True)

    def test_non_regular_server_file_stops_before_installation(self):
        for filename, accept_eula in (("server.properties", False), ("user_jvm_args.txt", False),
                                      ("eula.txt", True)):
            with self.subTest(filename=filename):
                target = self.instance / filename
                target.mkdir(parents=True)
                self.assert_install_stops_before_writes(f"expected a regular file at .*{filename}",
                                                       force=False, accept_eula=accept_eula)
                target.rmdir()

    def test_jvm_args_appended_once_and_user_lines_kept(self):
        path = self.instance / "user_jvm_args.txt"
        path.parent.mkdir(parents=True)
        original = b"# comment\r\n-Xmx8G\r\n-Dcountryroads.scanThreads=3"
        path.write_bytes(original)
        with patch("sys.stdout", io.StringIO()):
            install_server.ensure_jvm_args(path)
            install_server.ensure_jvm_args(path)
        self.assertEqual(path.read_bytes(), original + b"\r\n-Dcountryroads.deferAll=true\r\n")

    def test_jvm_args_preserves_custom_value_and_ignores_comments(self):
        path = self.instance / "user_jvm_args.txt"
        path.parent.mkdir(parents=True)
        original = b"# -Dcountryroads.deferAll=true\n-Xmx8G -Dcountryroads.scanThreads=6 # tuned\n"
        path.write_bytes(original)
        with patch("sys.stdout", io.StringIO()):
            install_server.ensure_jvm_args(path)
            install_server.ensure_jvm_args(path)
        self.assertEqual(path.read_bytes(), original + b"-Dcountryroads.deferAll=true\n")

    def test_quoted_jvm_args_keep_custom_values(self):
        path = self.instance / "user_jvm_args.txt"
        path.parent.mkdir(parents=True)
        original = b'"-Dcountryroads.scanThreads=6"\n\'-Dcountryroads.deferAll=false\'\n'
        path.write_bytes(original)
        install_server.ensure_jvm_args(path)
        self.assertEqual(path.read_bytes(), original)

    def test_failed_jvm_args_write_keeps_original(self):
        path = self.instance / "user_jvm_args.txt"
        path.parent.mkdir(parents=True)
        path.write_bytes(b"-Xmx8G\n")
        with patch.object(install_server.os, "fsync", side_effect=OSError("disk full")):
            with self.assertRaisesRegex(OSError, "disk full"):
                install_server.ensure_jvm_args(path)
        self.assertEqual(path.read_bytes(), b"-Xmx8G\n")
        self.assertEqual(list(path.parent.iterdir()), [path])

    def test_install_updates_properties_after_overrides(self):
        digest = "a" * 40
        metadata = {"url": "https://example.com/zh_cn.zip?test=value", "sha1": digest, "asset": "zh_cn.zip"}
        (self.bundle / "server-resource-pack.json").write_text(json.dumps(metadata), encoding="utf-8")
        (self.bundle / "overrides" / "server" / "server.properties").write_bytes(
            b"# resource-pack=comment\\\r\n"
            b"motd=Test server\r\n"
            b"  resource-pack : old\\\r\n"
            b"    url\r\n"
            b"level-name=custom\\\r\n"
            b"    world\r\n"
            b"resource-pack-sha\\u0031=old\r\n"
            b"require-resource-pack true\r\n"
            b"# keep this line")
        args = Namespace(target=self.instance, skip_neoforge=True, force=False,
                         allow_missing=False, accept_eula=False)
        with patch("verify_pack.load_lock", return_value={"server": {}}), \
                patch("verify_pack.verify", return_value=[]), patch("sys.stdout", io.StringIO()) as output:
            self.assertEqual(install_server.install(args), 0)
        self.assertIn("Updated resource-pack, resource-pack-sha1, require-resource-pack", output.getvalue())
        self.assertIn("Added resource-pack-prompt", output.getvalue())
        path = self.instance / "server.properties"
        expected = (
            b"# resource-pack=comment\\\r\n"
            b"motd=Test server\r\n"
            b"resource-pack=https\\://example.com/zh_cn.zip?test\\=value\r\n"
            b"level-name=custom\\\r\n"
            b"    world\r\n"
            b"resource-pack-sha1=" + digest.encode("ascii") + b"\r\n"
            b"require-resource-pack=false\r\n"
            b"# keep this line\r\n"
            b'resource-pack-prompt={"text"\\:"\\u6574\\u5408\\u5305\\u8865\\u5145\\u6c49\\u5316'
            b'\\uff0c\\u63a5\\u53d7\\u540e\\u663e\\u793a\\u4e2d\\u6587"}\r\n')
        self.assertEqual(path.read_bytes(), expected)
        with patch.object(install_server, "atomic_output") as write:
            install_server.update_server_properties(path, install_server.resource_pack_properties())
            write.assert_not_called()

    def test_server_properties_defaults_and_missing_metadata(self):
        self.instance.mkdir()
        path = self.instance / "server.properties"
        values = install_server.resource_pack_properties()
        self.assertEqual(values, {})
        install_server.update_server_properties(path, values)
        self.assertEqual(path.read_bytes(), b"level-type=minecraft:normal\nlevel-name=world\ndifficulty=normal\n")
        path.write_bytes(b"motd=existing")
        install_server.update_server_properties(path, values)
        self.assertEqual(path.read_bytes(), b"motd=existing")

    def test_source_url_validates_host_scheme_and_quotes_spaces(self):
        entry = {
            "path": "mods/a.jar",
            "source": {"provider": "modrinth", "url": "https://cdn.modrinth.com/data/a b.jar"},
        }
        self.assertEqual(install_server.source_url(entry), "https://cdn.modrinth.com/data/a%20b.jar")
        for bad_source in (
            {"provider": "modrinth", "url": "http://cdn.modrinth.com/data/a.jar"},
            {"provider": "modrinth", "url": "https://evil.example/a.jar"},
            {"provider": "github", "url": "https://github.com/other/repo/releases/download/latest/a.jar"},
            {"provider": "curseforge", "download_url": "https://example.com/a.jar"},
        ):
            with self.subTest(bad_source=bad_source):
                with self.assertRaisesRegex(ValueError, "unsupported download URL"):
                    install_server.source_url({"path": "mods/a.jar", "source": bad_source})

    def test_download_rejects_http_redirect(self):
        class HttpRedirectResponse(io.BytesIO):
            def geturl(self):
                return "http://cdn.modrinth.com/downgraded.jar"

        self.instance.mkdir()
        target = self.instance / "mod.jar"
        with patch.object(install_server, "urlopen", return_value=HttpRedirectResponse(b"data")):
            with self.assertRaisesRegex(ValueError, "redirected away from HTTPS"):
                install_server.download("https://cdn.modrinth.com/mod.jar", target, {})
        self.assertFalse(target.exists())
        self.assertEqual(list(self.instance.iterdir()), [])

    def test_fetch_mod_redownloads_corrupt_file_unless_strict_cache(self):
        good = b"valid-mod"
        sha256 = hashlib.sha256(good).hexdigest()
        sha512 = hashlib.sha512(good).hexdigest()
        entry = {
            "path": "mods/a.jar",
            "sha256": sha256,
            "source": {
                "provider": "modrinth",
                "url": "https://cdn.modrinth.com/data/a.jar",
                "sha512": sha512,
            },
        }
        self.instance.mkdir()
        target = self.instance / "a.jar"
        target.write_bytes(b"corrupt")

        with patch.object(install_server, "download") as dl:
            with self.assertRaisesRegex(ValueError, "SHA256 mismatch"):
                install_server.fetch_mod(entry, target, strict_cache=True)
            dl.assert_not_called()

        expected_hashes = {"sha1": hashlib.sha1(good).hexdigest(), "sha256": sha256, "sha512": sha512}
        with patch.object(install_server, "download", return_value=(expected_hashes, len(good))) as dl:
            url, hashes, size = install_server.fetch_mod(entry, target, strict_cache=False)
        dl.assert_called_once()
        self.assertEqual(url, "https://cdn.modrinth.com/data/a.jar")
        self.assertEqual(hashes, expected_hashes)
        self.assertEqual(size, len(good))


if __name__ == "__main__":
    unittest.main()
