"""GitHub loader contract. Exercise failure cases without network or athlete data."""
from hashlib import sha256
from io import BytesIO
import json
import re
import unittest
from unittest.mock import patch

from tools.check_release import ROOT, SKILL_PATH, check, fetch, release_url
from tools.export_engine import FILES, notes, skill_text, validate


PIN = json.loads((ROOT / "release.json").read_text(encoding="utf-8"))
ARCHIVE = ROOT / "releases" / PIN["version"] / "SKILL.md"
RAW = (ARCHIVE if ARCHIVE.exists() else ROOT / SKILL_PATH).read_bytes()
# Verify the shipped release independently of sources being prepared for the next one.
SECTIONS = re.findall(r"^# (.*?\n)\nEnd section \d/3 · [0-9a-f]+", RAW.decode(), re.M | re.S)
STAMPS = [sha256(body.encode()).hexdigest()[:12] for body in SECTIONS]


def prompts(name):
    page = (ROOT / name).read_text(encoding="utf-8")
    return re.findall(r"^```text\n(.*?)\n```", page, re.M | re.S)


class Release(unittest.TestCase):
    def test_pin_matches_shipped_skill_and_markers(self):
        body = check(RAW, PIN)
        self.assertEqual(len(SECTIONS), 3)
        for name, section in zip(FILES, SECTIONS):
            self.assertTrue(section.startswith(f"{name} {PIN['version']}\n"))
        self.assertEqual(PIN["section_markers"], STAMPS)
        self.assertEqual(re.findall(r"^# (.+) v\d+\.\d+$", body, re.M), list(FILES))
        self.assertEqual(re.findall(r"^End section \d/3 · ([0-9a-f]+)$", body, re.M), STAMPS)

    def test_released_sources_reproduce_the_shipped_skill(self):
        # A new source version may be reviewed before publishing its loader pin.
        # Once that version is released, the generated file must match exactly.
        if validate(notes()) == PIN["version"]:
            self.assertEqual(skill_text(notes()).encode(), RAW)

    def test_current_release_has_linked_notes(self):
        notes_text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        version = PIN["version"]
        self.assertRegex(notes_text, rf"(?m)^## {re.escape(version)} — \d{{4}}-\d{{2}}-\d{{2}}$")
        self.assertIn("CHANGELOG.md", readme)

    def test_interactive_help_routes_to_the_single_start_prompt(self):
        install = (ROOT / "install.md").read_text()
        onboarding = (ROOT / "onboarding-prompt.md").read_text()
        self.assertIn("README.md#set-up-your-coach", install)
        self.assertIn("README.md#set-up-your-coach", onboarding)
        self.assertNotIn(release_url(PIN), prompts("onboarding-prompt.md")[0])
        self.assertIn("Before any private access", prompts("onboarding-prompt.md")[0])
        self.assertNotIn(release_url(PIN), prompts("install.md")[-1])

    def test_no_floating_or_cross_host_pin(self):
        for bad in ("main", "HEAD", "abc123", "a" * 40 + "?x", "https://example.org"):
            with self.assertRaises(ValueError):
                release_url({**PIN, "commit": bad})

    def test_corruption_and_truncation(self):
        for bad in (b"", RAW[:-1], RAW + b"\n", RAW.replace(PIN["version"].encode(), b"v0.0", 1),
                    RAW.replace(b"FTP", b"ZZZ", 1), b"<html>Sign in</html>"):
            with self.assertRaises(ValueError):
                check(bad, PIN)
        with self.assertRaises(ValueError):
            check(RAW, {**PIN, "version": "v1.0"})

    @patch("tools.check_release.build_opener")
    def test_http_errors_do_not_trigger_other_releases(self, opener):
        client = opener.return_value
        for status in (200, 206, 301, 403, 404, 429, 503):
            response = BytesIO(RAW)
            response.status = status
            client.open.return_value = response
            if status == 200:
                self.assertEqual(fetch(PIN), RAW.decode())
            else:
                with self.assertRaises(ValueError):
                    fetch(PIN)
            client.open.assert_called_once_with(release_url(PIN), timeout=20)
            client.reset_mock()
        client.open.side_effect = TimeoutError()
        with self.assertRaises(TimeoutError):
            fetch(PIN)

    def test_prompts_use_identical_release_before_private_reads(self):
        setup, = prompts("README.md")
        probe, expected, update = prompts("install.md")
        self.assertIn("release.json", update)
        common = setup.split("\n\n")[0]
        for filename in ("daily-automation.md", "weekly-automation.md"):
            prompt, = prompts(filename)
            self.assertEqual(prompt.split("\n\n")[0], common)
            self.assertNotIn("If no engine is installed", prompt)
            self.assertNotIn("v3.", prompt)
            self.assertNotIn("# Cycling coach engine", prompt)
            self.assertIn("read-only", prompt)
        self.assertIn(PIN["sha256"], common)
        self.assertIn("report it and stop", common)
        self.assertIn("Never send personal data", common)
        for text in (setup, probe):
            self.assertEqual(text.count(release_url(PIN)), 1)
        for stamp in STAMPS:
            self.assertIn(stamp, common)
            self.assertNotIn(stamp, probe)
        self.assertEqual(expected.splitlines(), [
            line for line in RAW.decode().splitlines() if line.startswith("End ")
        ])


class ComputationRelease(unittest.TestCase):
    def test_active_computation_matches_reviewed_bundle(self):
        raw = (ROOT / "docs/scoring-manifest.candidate.json").read_bytes()
        self.assertEqual(PIN["computation"]["manifest"], json.loads(raw))
        self.assertEqual(PIN["computation"]["manifest_sha256"], sha256(raw).hexdigest())
        self.assertRegex(PIN["computation"]["manifest"]["commit"], r"^[0-9a-f]{40}$")

    def test_loaders_anchor_optional_execution_and_preserve_fallback(self):
        for filename in ("README.md", "daily-automation.md", "weekly-automation.md"):
            common = prompts(filename)[0].split("\n\n")[0]
            computation = PIN["computation"]
            self.assertIn(computation["manifest_sha256"], common)
            self.assertIn(computation["manifest"]["commit"], common)
            self.assertIn(computation["manifest"]["algorithm_version"], common)
            self.assertIn("before any execution", common)
            self.assertIn("continue qualitative coaching", common)
            self.assertIn("do not derive scores from its restricted figures", common)

    def test_v48_rollback_preserves_exact_skill_and_loader_agreement(self):
        archive = ROOT / "releases/v4.8"
        previous = json.loads((archive / "release.json").read_text())
        check((archive / "SKILL.md").read_bytes(), previous)
        setup = re.findall(r"^```text\n(.*?)\n```", (archive / "README.md").read_text(), re.M | re.S)[0]
        for filename in ("daily-automation.md", "weekly-automation.md"):
            loader = re.findall(r"^```text\n(.*?)\n```", (archive / filename).read_text(), re.M | re.S)[0]
            self.assertEqual(loader.split("\n\n")[0], setup.split("\n\n")[0])
        self.assertIn(previous["commit"], setup)
        self.assertIn(previous["sha256"], setup)
