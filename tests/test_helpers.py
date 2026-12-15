from __future__ import annotations

import csv
import hashlib
import io
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]


class HelperTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def run_helper(self, skill, script, *args):
        return subprocess.run([sys.executable, str(ROOT / "skills/official" / skill / "scripts" / script), *map(str, args)], capture_output=True, text=True)

    def test_csv_profile_preserves_duplicate_headers_and_reports_ragged_rows(self):
        source = self.root / "input.csv"
        source.write_text("\ufeffid,name,name\n001,甲,\n002,乙,备注\n003,丙\n", encoding="utf-8")
        result = self.run_helper("csv-cleaning", "profile_csv.py", source, "--delimiter", ",")
        self.assertEqual(0, result.returncode, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(3, data["rows"])
        self.assertEqual(["name"], data["duplicate_headers"])
        self.assertEqual([4], data["ragged_row_lines"])
        self.assertEqual(2, data["columns"][2]["empty"])
        self.assertIn("001", source.read_text(encoding="utf-8"))

    def test_csv_explicit_encoding_and_empty_file(self):
        source = self.root / "gb.csv"
        source.write_bytes("编号;值\n001;中文\n".encode("gb18030"))
        result = self.run_helper("csv-cleaning", "profile_csv.py", source, "--encoding", "gb18030", "--delimiter", ";")
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual("编号", json.loads(result.stdout)["columns"][0]["name"])
        source.write_bytes(b"")
        result = self.run_helper("csv-cleaning", "profile_csv.py", source)
        self.assertNotEqual(0, result.returncode)
        self.assertIn("error", json.loads(result.stderr))

    def test_jsonl_checks_all_rows_and_rejects_non_finite_json(self):
        source = self.root / "input.jsonl"
        source.write_text('{"id":1}\n\n[1,2]\n{"broken":}\nNaN\n', encoding="utf-8")
        result = self.run_helper("json-transform", "validate_jsonl.py", source)
        self.assertNotEqual(0, result.returncode)
        data = json.loads(result.stdout)
        self.assertEqual(2, data["valid"])
        self.assertEqual(1, data["blank"])
        self.assertEqual([4, 5], [error["line"] for error in data["errors"]])
        source.write_text('{"id":1}\n{"id":2}\n', encoding="utf-8")
        self.assertEqual(0, self.run_helper("json-transform", "validate_jsonl.py", source).returncode)

    def test_sqlite_inspection_is_read_only_and_missing_path_is_not_created(self):
        source = self.root / "with space.db"
        with sqlite3.connect(source) as db:
            db.execute("create table sample(id integer primary key, name text)")
            db.execute("insert into sample values(1, '甲')")
            db.execute("create index sample_name on sample(name)")
        before = hashlib.sha256(source.read_bytes()).hexdigest()
        result = self.run_helper("sqlite-analysis", "inspect_sqlite.py", source)
        self.assertEqual(0, result.returncode, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual({"sample", "sample_name"}, {item["name"] for item in data["objects"]})
        self.assertEqual(before, hashlib.sha256(source.read_bytes()).hexdigest())
        missing = self.root / "missing.db"
        self.assertNotEqual(0, self.run_helper("sqlite-analysis", "inspect_sqlite.py", missing).returncode)
        self.assertFalse(missing.exists())

    def test_xlsx_audit_reports_formula_caches_errors_hidden_sheets_and_links(self):
        source = self.root / "sample.xlsx"
        ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
        with zipfile.ZipFile(source, "w") as archive:
            archive.writestr("xl/workbook.xml", f'<workbook {ns}><sheets><sheet name="Data" sheetId="1"/><sheet name="Hidden" sheetId="2" state="hidden"/></sheets></workbook>')
            archive.writestr("xl/worksheets/sheet1.xml", f'<worksheet {ns}><sheetData><row r="1"><c r="A1"><f>1+1</f><v>2</v></c><c r="B1"><f>A1*2</f></c><c r="C1" t="e"><v>#REF!</v></c></row></sheetData></worksheet>')
            archive.writestr("xl/externalLinks/externalLink1.xml", "<externalLink/>")
        result = self.run_helper("spreadsheet-audit", "audit_xlsx.py", source)
        self.assertEqual(0, result.returncode, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(["Hidden"], data["hidden_sheets"])
        self.assertEqual(1, len(data["external_links"]))
        sheet = data["worksheets"][0]
        self.assertEqual(2, sheet["formula_count"])
        self.assertEqual(["B1"], sheet["missing_formula_cache"])
        self.assertEqual([{"cell": "C1", "value": "#REF!"}], sheet["errors"])

    def test_file_plan_handles_destination_tree_collisions_and_stays_read_only(self):
        source = self.root / "source"
        target = source / "sorted"
        (source / "nested").mkdir(parents=True)
        (target / "txt").mkdir(parents=True)
        (source / "a.txt").write_text("one", encoding="utf-8")
        (source / "nested/a.txt").write_text("two", encoding="utf-8")
        (source / "README").write_text("no extension", encoding="utf-8")
        (target / "txt/a.txt").write_text("already exists", encoding="utf-8")
        result = self.run_helper("file-organizer", "plan_files.py", source, "--destination", target, "--recursive")
        self.assertEqual(0, result.returncode, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(3, len(data["files"]))
        self.assertEqual(2, data["collisions"])
        self.assertTrue((source / "a.txt").exists())
        self.assertFalse((target / "no-extension").exists())

    def test_flashcard_export_escapes_fields_and_preserves_existing_output(self):
        source = self.root / "cards.csv"
        with source.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=["question", "answer", "tags"])
            writer.writeheader()
            writer.writerow({"question": "<概念>?", "answer": "第一行\n第二行\t末尾", "tags": "学习"})
        output = self.root / "cards.tsv"
        result = self.run_helper("spaced-repetition", "cards_to_tsv.py", source, "--out", output)
        self.assertEqual(0, result.returncode, result.stderr)
        rows = list(csv.reader(io.StringIO(output.read_text(encoding="utf-8")), delimiter="\t"))
        self.assertEqual(["question", "answer", "tags"], rows[0])
        self.assertEqual("&lt;概念&gt;?", rows[1][0])
        self.assertEqual("第一行<br>第二行&#9;末尾", rows[1][1])
        before = output.read_bytes()
        self.assertNotEqual(0, self.run_helper("spaced-repetition", "cards_to_tsv.py", source, "--out", output).returncode)
        self.assertEqual(before, output.read_bytes())


if __name__ == "__main__":
    unittest.main()
