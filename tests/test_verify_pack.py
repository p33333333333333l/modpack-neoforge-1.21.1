import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from verify_pack import BASELINE, load_lock, verify


def _sha256(data):
    return hashlib.sha256(data).hexdigest()


class LockTests(unittest.TestCase):
    def test_case_collisions_are_checked_per_side(self):
        client = dict(path="mods/A.jar", side="client", version="1", sha256="0" * 64, source=None)
        server = dict(client, path="mods/a.jar", side="server")
        with TemporaryDirectory() as directory:
            lock = Path(directory) / "pack.lock.json"
            lock.write_text(json.dumps(dict(BASELINE, files=[client, server])), encoding="utf-8")
            self.assertIn("mods/A.jar", load_lock(lock)["client"])
            server["side"] = "both"
            lock.write_text(json.dumps(dict(BASELINE, files=[client, server])), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate client target"):
                load_lock(lock)

    def test_each_side_requires_at_least_one_jar(self):
        jar = {"path": "mods/example.jar", "version": "1", "sha256": "0" * 64, "source": None}
        pack = dict(jar, side="client", path="resourcepacks/example.zip")
        with TemporaryDirectory() as directory:
            lock = Path(directory) / "pack.lock.json"
            for files, missing_side in (([], "client"),
                                        ([dict(jar, side="client")], "server"),
                                        ([pack, dict(jar, side="server")], "client")):
                with self.subTest(missing_side=missing_side, files=files):
                    lock.write_text(json.dumps(dict(BASELINE, files=files)), encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, f"lock has no {missing_side} JARs"):
                        load_lock(lock)


class VerifyTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.instance = Path(temporary.name).resolve()
        (self.instance / "mods").mkdir()

    def test_verify_passes_for_valid_jars_and_client_packs(self):
        jar_bytes = b"jar-content"
        pack_bytes = b"pack-content"
        (self.instance / "mods" / "a.jar").write_bytes(jar_bytes)
        (self.instance / "resourcepacks").mkdir()
        (self.instance / "resourcepacks" / "locked.zip").write_bytes(pack_bytes)
        # Extra user resource packs are allowed.
        (self.instance / "resourcepacks" / "user-extra.zip").write_bytes(b"user")
        expected = {
            "mods/a.jar": {"sha256": _sha256(jar_bytes)},
            "resourcepacks/locked.zip": {"sha256": _sha256(pack_bytes)},
        }
        self.assertEqual(verify(self.instance, expected), [])

    def test_verify_reports_missing_extra_and_sha256_mismatch(self):
        good = b"good"
        (self.instance / "mods" / "wrong.jar").write_bytes(b"bad")
        (self.instance / "mods" / "extra.JAR").write_bytes(b"extra")
        (self.instance / "shaderpacks").mkdir()
        (self.instance / "shaderpacks" / "bad.zip").write_bytes(b"corrupt")
        expected = {
            "mods/missing.jar": {"sha256": _sha256(good)},
            "mods/wrong.jar": {"sha256": _sha256(good)},
            "shaderpacks/bad.zip": {"sha256": _sha256(good)},
            "datapacks/missing.zip": {"sha256": _sha256(good)},
        }
        errors = verify(self.instance, expected)
        self.assertIn("missing: mods/missing.jar", errors)
        self.assertIn("extra: mods/extra.JAR", errors)
        self.assertTrue(any(e.startswith("SHA256 mismatch: mods/wrong.jar (") for e in errors))
        self.assertTrue(any(e.startswith("SHA256 mismatch: shaderpacks/bad.zip (") for e in errors))
        self.assertIn("missing: datapacks/missing.zip", errors)

    def test_verify_rejects_symlinked_jar_and_pack(self):
        real = self.instance / "real.bin"
        real.write_bytes(b"data")
        (self.instance / "mods" / "link.jar").symlink_to(real)
        (self.instance / "resourcepacks").mkdir()
        (self.instance / "resourcepacks" / "link.zip").symlink_to(real)
        expected = {
            "mods/link.jar": {"sha256": _sha256(b"data")},
            "resourcepacks/link.zip": {"sha256": _sha256(b"data")},
        }
        errors = verify(self.instance, expected)
        self.assertIn("not a regular JAR file: mods/link.jar", errors)
        self.assertIn("missing: resourcepacks/link.zip", errors)
