import unittest
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from storage import load_records, save_records
from logic import validate_records


class TestStorage(unittest.TestCase):
    def test_save_and_load(self):
        records = [
            {"id": 1, "title": "Борщ", "category": "суп", "amount": 4, "completed": False},
            {"id": 2, "title": "Щи", "category": "суп", "amount": 3, "completed": True},
        ]
        with TemporaryDirectory() as folder:
            path = Path(folder) / "data.json"
            save_records(path, records)
            restored = load_records(path)
        self.assertEqual(restored, records)

    def test_missing_file_returns_empty(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "data.json"
            self.assertEqual(load_records(path), [])

    def test_empty_list_file(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "data.json"
            path.write_text("[]", encoding="utf-8")
            records = load_records(path)
            validate_records(records)
            self.assertEqual(records, [])

    def test_broken_json(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "data.json"
            path.write_text("{not json", encoding="utf-8")
            with self.assertRaises(json.JSONDecodeError):
                load_records(path)

    def test_bad_root_structure(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "data.json"
            path.write_text('{"a": 1}', encoding="utf-8")
            records = load_records(path)
            with self.assertRaises(ValueError):
                validate_records(records)

    def test_duplicate_ids(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "data.json"
            path.write_text(
                '[{"id":1,"title":"A","category":"c","amount":1,"completed":false},'
                '{"id":1,"title":"B","category":"c","amount":1,"completed":false}]',
                encoding="utf-8",
            )
            records = load_records(path)
            with self.assertRaises(ValueError):
                validate_records(records)


if __name__ == "__main__":
    unittest.main()