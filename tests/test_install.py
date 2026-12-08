import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def run_install(target, *extra):
    if os.name == "nt":
        cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(REPO / "install.ps1"),
               "-Target", str(target), *extra]
    else:
        cmd = ["bash", str(REPO / "install.sh"), str(target), *extra]
    return subprocess.run(cmd, capture_output=True, text=True)


class InstallTests(unittest.TestCase):
    def test_install_copies_skill_and_router_runs(self):
        with tempfile.TemporaryDirectory() as td:
            r = run_install(td)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            dst = Path(td) / "kmd-ba-po"
            for f in ("SKILL.md", "manifest.json", "tools/route.py", "agents/ba.md", "library/docs/brd.md"):
                self.assertTrue((dst / f).is_file(), f)
            out = subprocess.run([sys.executable, str(dst / "tools" / "route.py"), "write an SRS for a payments app"],
                                 capture_output=True, text=True)
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertEqual(json.loads(out.stdout)["doc_type"], "SRS")

    def test_second_run_without_force_fails_and_force_succeeds(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(run_install(td).returncode, 0)
            self.assertNotEqual(run_install(td).returncode, 0)
            flag = "-Force" if os.name == "nt" else "--force"
            self.assertEqual(run_install(td, flag).returncode, 0)

    def test_no_pycache_installed(self):
        with tempfile.TemporaryDirectory() as td:
            run_install(td)
            self.assertEqual(list((Path(td) / "kmd-ba-po").rglob("__pycache__")), [])


if __name__ == "__main__":
    unittest.main()
