import hashlib
import io
import os
import tempfile
from argparse import Namespace
from pathlib import Path
from threading import Event
import unittest
from unittest.mock import patch

from tools import install_server
import verify_pack


LEGACY_PACK_URL = (f"https://github.com{install_server.GITHUB_PREFIX}v1.0.0/"
                   "modpack-neoforge-1.21.1-zh_cn-012345abcdef.zip").encode("ascii")


class JarResponse(io.BytesIO):
    def geturl(self):
        return "https://cdn.modrinth.com/"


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
        expected = {"mods/locked.jar": {"source": None}}
        with patch("verify_pack.load_lock", return_value={"server": expected}), \
                patch.object(install_server, "install_neoforge") as neoforge, \
                patch.object(install_server, "stage_mod") as fetch:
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

    def test_install_removes_legacy_properties_and_keeps_unrelated_bytes(self):
        self.instance.mkdir()
        path = self.instance / "server.properties"
        escaped_url = LEGACY_PACK_URL.replace(b":", b"\\:", 1)
        origin, asset = escaped_url.rsplit(b"/", 1)
        path.write_bytes(
            b"# resource-pack=comment\\\r\n"
            b"motd=Test server\r\n"
            b"  resource-pack : " + origin + b"/\\\r\n"
            b"    " + asset + b"\r\n"
            b"level-name=custom\\\r\n"
            b"    world\n"
            b"resource-pack-sha\\u0031=old\r\n"
            b"require-resource-pack false\r\n"
            b"resource-pack-prompt=old\r\n"
            b"resource-pack-id=local\r"
            b"# keep this line")
        if os.name == "posix":
            path.chmod(0o640)
        self.assertEqual(self.install_jars([]), 0)
        expected = (b"# resource-pack=comment\\\r\nmotd=Test server\r\nlevel-name=custom\\\r\n"
                    b"    world\nresource-pack-id=local\r# keep this line")
        self.assertEqual(path.read_bytes(), expected)
        if os.name == "posix":
            self.assertEqual(path.stat().st_mode & 0o777, 0o640)
        inode = path.stat().st_ino
        self.assertEqual(self.install_jars([]), 0)
        self.assertEqual(path.read_bytes(), expected)
        self.assertEqual(path.stat().st_ino, inode)

    def test_new_install_ignores_leftover_resource_pack_metadata(self):
        # Extracting a new server ZIP over an old one can leave this file in the bundle.
        metadata = self.bundle / "server-resource-pack.json"
        metadata.write_bytes(b"not JSON")
        self.assertEqual(self.install_jars([]), 0)
        self.assertEqual((self.instance / "server.properties").read_bytes(),
                         b"level-type=minecraft:normal\nlevel-name=world\ndifficulty=normal\n")

    def test_server_properties_keeps_custom_packs(self):
        self.instance.mkdir()
        path = self.instance / "server.properties"
        for urls in (
            (),
            (b"",),
            (LEGACY_PACK_URL.replace(b"github.com", b"example.com"),),
            (LEGACY_PACK_URL.replace(b"releases/download", b"releases/other"),),
            (LEGACY_PACK_URL.replace(b"012345abcdef", b"012345ABCDEF"),),
            (LEGACY_PACK_URL + b"?custom=true",),
            (b"https\\://example.com/custom.zip",),
            (LEGACY_PACK_URL, b"https://example.com/custom.zip"),
            (b"https://example.com/custom.zip", LEGACY_PACK_URL),
        ):
            with self.subTest(urls=urls):
                original = (b"# resource-pack=" + LEGACY_PACK_URL + b"\r\n"
                            + b"".join(b"resource-pack=" + url + b"\r\n" for url in urls)
                            + b"resource-pack-sha1=custom\r\nrequire-resource-pack=true\r\n"
                              b"resource-pack-prompt=custom")
                path.write_bytes(original)
                with patch.object(install_server, "atomic_output") as write:
                    install_server.update_server_properties(path)
                    write.assert_not_called()
                self.assertEqual(path.read_bytes(), original)

    def test_failed_legacy_resource_pack_cleanup_keeps_original(self):
        self.instance.mkdir()
        path = self.instance / "server.properties"
        original = b"resource-pack=" + LEGACY_PACK_URL + b"\nmotd=existing\n"
        path.write_bytes(original)
        with patch.object(install_server.os, "fsync", side_effect=OSError("disk full")):
            with self.assertRaisesRegex(OSError, "disk full"):
                install_server.update_server_properties(path)
        self.assertEqual(path.read_bytes(), original)
        self.assertEqual(list(self.instance.iterdir()), [path])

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

    def jar_entry(self, name, contents, *, manual=False, with_sha512=False):
        source = None if manual else {"provider": "modrinth", "url": f"https://cdn.modrinth.com/{name}"}
        if with_sha512:
            source["sha512"] = hashlib.sha512(contents).hexdigest()
        return {"side": "server", "path": f"mods/{name}", "source": source,
                "sha256": hashlib.sha256(contents).hexdigest()}

    def install_jars(self, entries, *, allow_missing=False, skip_neoforge=True):
        args = Namespace(target=self.instance, skip_neoforge=skip_neoforge, force=False,
                         allow_missing=allow_missing, accept_eula=False)
        with patch("verify_pack.load_lock", return_value={"server": {entry["path"]: entry for entry in entries}}), \
                patch("sys.stdout", io.StringIO()):
            return install_server.install(args)

    def test_manual_preflight_rejects_missing_and_corrupt_before_work(self):
        manual = self.jar_entry("manual.jar", b"locked", manual=True)
        auto = self.jar_entry("auto.jar", b"downloadable")
        target = self.instance / manual["path"]
        for corrupt in (False, True):
            with self.subTest(corrupt=corrupt):
                if corrupt:
                    target.parent.mkdir(parents=True)
                    target.write_bytes(b"corrupt")
                with patch.object(install_server, "install_neoforge") as neoforge, \
                        patch.object(install_server, "stage_mod") as stage, \
                        patch("sys.stderr", io.StringIO()) as errors:
                    self.assertEqual(self.install_jars([auto, manual], allow_missing=corrupt, skip_neoforge=False), 1)
                neoforge.assert_not_called()
                stage.assert_not_called()
                self.assertIn("Manual install:", errors.getvalue())
                self.assertIn("SHA256 mismatch:" if corrupt else "missing:", errors.getvalue())
                self.assertFalse(self.target.exists())

    def test_failed_download_discards_successfully_staged_replacement(self):
        good = self.jar_entry("good.jar", b"new")
        bad = self.jar_entry("bad.jar", b"valid", with_sha512=True)
        bad["source"]["sha512"] = hashlib.sha512(b"different").hexdigest()
        target = self.instance / good["path"]
        target.parent.mkdir(parents=True)
        target.write_bytes(b"old")
        staged = Event()
        original_stage = install_server.stage_mod

        def tracked_stage(entry, mods, staging):
            result = original_stage(entry, mods, staging)
            if entry == good:
                self.assertEqual(result[0].read_bytes(), b"new")
                staged.set()
            return result

        def respond(request, timeout):
            if request.full_url == good["source"]["url"]:
                return JarResponse(b"new")
            self.assertTrue(staged.wait(2), "good download was not staged")
            self.assertEqual(target.read_bytes(), b"old")
            return JarResponse(b"valid")

        with patch.object(install_server, "urlopen", side_effect=respond), \
                patch.object(install_server, "stage_mod", side_effect=tracked_stage):
            with self.assertRaisesRegex(ValueError, r"mods/bad\.jar.*SHA512 mismatch"):
                self.install_jars([good, bad])
        self.assertEqual(target.read_bytes(), b"old")
        self.assertEqual(list(target.parent.iterdir()), [target])
        self.assertFalse(self.target.exists())

    def test_success_preserves_matching_jar_and_computes_only_required_digests(self):
        cached = self.jar_entry("cached.jar", b"cached")
        replaced = self.jar_entry("replaced.jar", b"new", with_sha512=True)
        added = self.jar_entry("added.jar", b"added")
        manual = self.jar_entry("manual.jar", b"manual", manual=True)
        matched = self.instance / cached["path"]
        old = self.instance / replaced["path"]
        matched.parent.mkdir(parents=True)
        matched.write_bytes(b"cached")
        old.write_bytes(b"old")
        cached_inode = matched.stat().st_ino
        responses = {replaced["source"]["url"]: b"new", added["source"]["url"]: b"added"}

        def respond(request, timeout):
            return JarResponse(responses[request.full_url])

        with patch.object(install_server, "urlopen", side_effect=respond) as urlopen, \
                patch.object(install_server.hashlib, "new", wraps=hashlib.new) as digest, \
                patch("verify_pack.verify", wraps=verify_pack.verify) as verify, \
                patch("sys.stderr", io.StringIO()) as errors:
            self.assertEqual(self.install_jars([cached, replaced, added, manual], allow_missing=True), 0)
        self.assertCountEqual([call.args[0] for call in digest.call_args_list], ["sha256"] * 4 + ["sha512"] * 2)
        self.assertEqual(urlopen.call_count, 2)
        verify.assert_called_once()
        self.assertIn("missing: mods/manual.jar (allowed manual install)", errors.getvalue())
        self.assertEqual(matched.stat().st_ino, cached_inode)
        self.assertEqual(old.read_bytes(), b"new")
        self.assertEqual((self.instance / added["path"]).read_bytes(), b"added")
        self.assertCountEqual([path.name for path in matched.parent.iterdir()], ["cached.jar", "replaced.jar", "added.jar"])

    def test_failed_final_verification_restores_replaced_and_removes_new_jar(self):
        replaced = self.jar_entry("replaced.jar", b"new")
        added = self.jar_entry("added.jar", b"new")
        manual = self.jar_entry("manual.jar", b"manual", manual=True)
        old = self.instance / replaced["path"]
        new = self.instance / added["path"]
        old.parent.mkdir(parents=True)
        old.write_bytes(b"old")
        (self.instance / manual["path"]).write_bytes(b"manual")
        real_verify = verify_pack.verify

        def reject_installed(instance, expected):
            self.assertEqual(old.read_bytes(), b"new")
            self.assertEqual(new.read_bytes(), b"new")
            (self.instance / manual["path"]).write_bytes(b"externally corrupted")
            return real_verify(instance, expected)

        with patch.object(install_server, "urlopen", side_effect=lambda *args, **kwargs: JarResponse(b"new")), \
                patch("verify_pack.verify", side_effect=reject_installed) as verify, \
                patch("sys.stderr", io.StringIO()) as errors:
            self.assertEqual(self.install_jars([replaced, added, manual], allow_missing=True), 1)
        verify.assert_called_once()
        self.assertIn("SHA256 mismatch: mods/manual.jar", errors.getvalue())
        self.assertEqual(old.read_bytes(), b"old")
        self.assertCountEqual([path.name for path in old.parent.iterdir()], ["replaced.jar", "manual.jar"])

    def test_failed_second_replace_restores_first_jar(self):
        first = self.jar_entry("first.jar", b"new")
        second = self.jar_entry("second.jar", b"new")
        targets = [self.instance / entry["path"] for entry in (first, second)]
        mods = targets[0].parent
        mods.mkdir(parents=True)
        for target in targets:
            target.write_bytes(target.name.encode())
        real_replace = Path.replace

        def replace(pending, target):
            if target == targets[1]:
                self.assertEqual(targets[0].read_bytes(), b"new")
                raise OSError("simulated second replacement failure")
            return real_replace(pending, target)

        with patch.object(install_server, "urlopen", side_effect=lambda *args, **kwargs: JarResponse(b"new")), \
                patch.object(Path, "replace", replace):
            with self.assertRaisesRegex(OSError, "simulated second replacement failure"):
                self.install_jars([first, second])
        for target in targets:
            self.assertEqual(target.read_bytes(), target.name.encode())
        self.assertCountEqual(list(mods.iterdir()), targets)

    def test_fetch_mods_returns_all_build_digests_for_download_and_cache_hit(self):
        contents = b"build artifact"
        entry = self.jar_entry("build.jar", contents)
        self.instance.mkdir()
        target = self.instance / "build-cache"
        result = {("server", entry["path"]): (entry["source"]["url"], {
            "sha1": hashlib.sha1(contents).hexdigest(), "sha256": hashlib.sha256(contents).hexdigest(),
            "sha512": hashlib.sha512(contents).hexdigest(),
        }, len(contents))}
        with patch.object(install_server, "urlopen", return_value=JarResponse(contents)) as urlopen:
            self.assertEqual(install_server.fetch_mods([entry], lambda entry: target, strict_cache=True), result)
            self.assertEqual(install_server.fetch_mods([entry], lambda entry: target, strict_cache=True), result)
        urlopen.assert_called_once()


if __name__ == "__main__":
    unittest.main()
