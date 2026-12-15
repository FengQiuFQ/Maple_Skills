"""Validate installable package content without executing upstream Skill scripts."""
from __future__ import annotations

import ast
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import unittest
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import library  # noqa: E402


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries, cls.errors = library.validate_all()

    def test_all_packages_are_valid_and_the_catalog_is_substantially_expanded(self):
        self.assertEqual([], self.errors)
        self.assertGreaterEqual(len(self.entries), 50)
        ids = [entry["id"] for entry, _ in self.entries]
        self.assertEqual(len(ids), len(set(ids)))
        for entry, files in self.entries:
            with self.subTest(skill=entry["id"]):
                paths = [file.rel for file in files]
                self.assertEqual(1, paths.count("SKILL.md"))
                self.assertFalse(any(path.endswith("/SKILL.md") for path in paths))
                self.assertTrue(entry["description"].strip())

    def test_imports_retain_licenses_pinned_sources_and_unchanged_resources(self):
        manifest = json.loads((ROOT / "catalog/public-skills.json").read_text(encoding="utf-8"))
        self.assertEqual(1, manifest["schema"])
        self.assertGreaterEqual(len(manifest["items"]), 20)
        indexed = {entry["id"] for entry, _ in self.entries}
        for item in manifest["items"]:
            with self.subTest(skill=item["id"]):
                self.assertIn(item["id"], indexed)
                target = ROOT / "skills" / item["id"]
                origin = json.loads((target / "ORIGIN.json").read_text(encoding="utf-8"))
                self.assertEqual(item["repository"], origin["repository"])
                self.assertEqual(item["commit"], origin["commit"])
                self.assertEqual(item["license"], origin["license"])
                self.assertRegex(origin["commit"], r"^[0-9a-f]{40}$")
                self.assertTrue((target / "LICENSE.txt").is_file())
                self.assertTrue((target / "NOTICE.md").is_file())
                changed = {change["path"] for change in origin["modifications"]}
                source_paths = {source["path"] for source in origin["upstream_files"]}
                self.assertLessEqual(changed, source_paths)
                for source in origin["upstream_files"]:
                    file = target / source["path"]
                    self.assertTrue(file.is_file(), source["path"])
                    if source["path"] not in changed:
                        self.assertEqual(source["sha256"], hashlib.sha256(file.read_bytes()).hexdigest(), source["path"])
                for source in origin["additional_sources"]:
                    self.assertRegex(source["commit"], r"^[0-9a-f]{40}$")
                    self.assertEqual(source["sha256"], hashlib.sha256((target / source["local_path"]).read_bytes()).hexdigest())

    def test_original_workflows_have_self_contained_cc0_licenses(self):
        manifest = json.loads((ROOT / "catalog/original-skills.json").read_text(encoding="utf-8"))
        indexed = {entry["id"] for entry, _ in self.entries}
        public = json.loads((ROOT / "catalog/public-skills.json").read_text(encoding="utf-8"))
        public_ids = {item["id"] for item in public["items"]}
        for item in manifest["items"]:
            with self.subTest(skill=item["id"]):
                self.assertIn(item["id"], indexed)
                self.assertNotIn(item["id"], public_ids)
                self.assertEqual("CC0-1.0", item["license"])
                self.assertEqual((ROOT / "LICENSE").read_bytes(), (ROOT / "skills" / item["id"] / "LICENSE.txt").read_bytes())

    def test_engineering_suites_have_all_companions_and_actual_runtime_mapping(self):
        suites = json.loads((ROOT / "catalog/suites.json").read_text(encoding="utf-8"))["suites"]
        self.assertEqual({"superpowers", "ponytail"}, {suite["id"] for suite in suites})
        indexed = {entry["id"] for entry, _ in self.entries}
        for suite in suites:
            self.assertIn(suite["entry_skill"], suite["skills"])
            self.assertLessEqual(set(suite["skills"]), indexed)
            for item_id in suite["skills"]:
                with self.subTest(suite=suite["id"], skill=item_id):
                    target = ROOT / "skills" / item_id
                    origin = json.loads((target / "ORIGIN.json").read_text(encoding="utf-8"))
                    self.assertEqual(suite["commit"], origin["commit"])
                    self.assertTrue((target / "references/maple-runtime.md").is_file())
                    self.assertTrue((target / "references/suite-index.md").is_file())
                    self.assertNotRegex((target / "SKILL.md").read_text(encoding="utf-8"), r"superpowers:[a-z-]+")

    def test_entrypoint_local_links_resolve_within_each_package(self):
        for entry, _ in self.entries:
            target = ROOT / entry["path"]
            text = (target / "SKILL.md").read_text(encoding="utf-8")
            # Fenced examples may legitimately illustrate files that a user will create later.
            text = re.sub(r"```.*?```|~~~.*?~~~", "", text, flags=re.S)
            for raw in re.findall(r"\[[^\]\n]*\]\(([^\s)]+)(?:\s+[^)]*)?\)", text):
                link = urllib.parse.unquote(raw.strip("<>"))
                if link.startswith(("#", "/", "$")) or urllib.parse.urlsplit(link).scheme:
                    continue
                relative = link.split("#", 1)[0].split("?", 1)[0]
                if not relative:
                    continue
                with self.subTest(skill=entry["id"], link=link):
                    resolved = (target / relative).resolve()
                    self.assertTrue(resolved.is_relative_to(target.resolve()))
                    self.assertTrue(resolved.exists(), f"Missing resource {relative}")

    def test_bundled_python_and_shell_helpers_have_valid_syntax(self):
        for entry, files in self.entries:
            for file in files:
                path = ROOT / entry["path"] / file.rel
                with self.subTest(skill=entry["id"], file=file.rel):
                    if path.suffix == ".py":
                        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
                    elif path.suffix == ".sh" or file.load().startswith((b"#!/usr/bin/env bash", b"#!/bin/bash")):
                        result = subprocess.run(["bash", "-n", str(path)], capture_output=True, text=True)
                        self.assertEqual(0, result.returncode, result.stderr)


if __name__ == "__main__":
    unittest.main()
