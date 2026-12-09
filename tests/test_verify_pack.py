import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from verify_pack import BASELINE, load_lock


class LockTests(unittest.TestCase):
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
