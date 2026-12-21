#!/usr/bin/env python3
"""Static package checks and negative fixtures, not a live MCP integration test."""
from pathlib import Path
import os
import shutil
import tempfile
import unittest

from validate import EXPECTED, MONITORING_CONTROLS, ROOT, validate


class PackageValidationTests(unittest.TestCase):
    def setUp(self):
        # Honor the host's scratch directory rather than a hard-coded temp path.
        self.temp = tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR"))
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in EXPECTED:
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)

    def append(self, name, content):
        path = self.root / name
        path.write_text(path.read_text(encoding="utf-8") + content, encoding="utf-8")

    def assert_error(self, message):
        self.assertTrue(any(message in error for error in validate(self.root)), message)

    def test_clean_package(self):
        self.assertEqual(validate(self.root), [])

    def test_missing_setup_guide(self):
        (self.root / "references/setup.md").unlink()
        self.assert_error("Missing required file")
        self.assert_error("Broken or escaping reference")

    def test_missing_readme_reports_error_without_crashing(self):
        (self.root / "README.md").unlink()
        self.assert_error("Missing required file: README.md")

    def test_broken_relative_reference(self):
        self.append("README.md", "\n[Missing guide](missing.md)\n")
        self.assert_error("Broken or escaping reference")

    def test_reference_escaping_package(self):
        self.append("README.md", "\n[Outside](../../outside.md)\n")
        self.assert_error("Broken or escaping reference")

    def test_private_host_path(self):
        self.append("README.md", "\n" + "/opt/" + "data/private-state.json\n")
        self.assert_error("Potential private data")

    def test_credential_pattern(self):
        self.append("README.md", "\n" + "ghp_" + "A" * 30 + "\n")
        self.assert_error("Potential private data")

    def test_unexpected_watch_state(self):
        (self.root / "watch-state.json").write_text("{}", encoding="utf-8")
        self.assert_error("Unexpected file")

    def test_missing_safeguard(self):
        path = self.root / "SKILL.md"
        path.write_text(path.read_text().replace("Never call `act` or `pay`", "Allow booking"))
        self.assert_error("Missing safeguard")

    def test_symlink_rejected(self):
        path = self.root / "LICENSE"
        path.unlink()
        path.symlink_to(ROOT / "LICENSE")
        self.assert_error("Symlink not allowed")

    def test_invalid_banner(self):
        (self.root / "assets/movie-seat-watcher.png").write_bytes(b"not a PNG")
        self.assert_error("Invalid PNG signature")

    def test_missing_onboarding_instruction(self):
        path = self.root / "README.md"
        path.write_text(path.read_text().replace("--agent hermes-agent", "--agent unknown"))
        self.assert_error("Missing onboarding detail")

    def test_each_missing_monitoring_control_is_detected(self):
        path = self.root / "SKILL.md"
        original = path.read_text(encoding="utf-8")
        for control in MONITORING_CONTROLS:
            with self.subTest(control=control):
                path.write_text(original.replace(control, "[removed]"), encoding="utf-8")
                self.assert_error(f"Missing monitoring control: {control}")
        path.write_text(original, encoding="utf-8")

    def test_monitoring_functionality_is_preserved(self):
        text = (self.root / "SKILL.md").read_text()
        for requirement in (
            "Optional monitoring", "explicit user-provided schedule",
            "finite run count", "Read back every created job",
            "Stop at the endpoint or immediately on cancellation",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)

    def test_missing_runtime_disclosures_are_detected(self):
        for name in ("README.md", "references/setup.md"):
            path = self.root / name
            original = path.read_text(encoding="utf-8")
            with self.subTest(name=name):
                path.write_text(original.replace("host-enforced", "[removed]"), encoding="utf-8")
                self.assert_error(f"Missing monitoring trust-boundary disclosure: {name}")
            path.write_text(original, encoding="utf-8")

    def test_missing_directory_readme_link(self):
        path = self.root / "SKILL.md"
        path.write_text(path.read_text().replace(
            "https://github.com/pradsdev/skills/tree/main/movie-seat-watcher#readme", "https://example.org"
        ))
        self.assert_error("Missing full README link")


if __name__ == "__main__":
    unittest.main()
