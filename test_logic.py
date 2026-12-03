import unittest
from logic import validate_records, add_record, find_records, set_completed, delete_record, statistics


class TestLogic(unittest.TestCase):
    def test_empty_statistics(self):
        stats = statistics([])
        self.assertEqual(stats["total"], 0)
        self.assertEqual(stats["done"], 0)
        self.assertEqual(stats["not_done"], 0)
        self.assertEqual(stats["amount_sum"], 0)
        self.assertEqual(stats["by_category"], {})

    def test_duplicate_titles(self):
        records = []
        add_record(records, "Борщ", "суп", 4)
        add_record(records, "Борщ", "суп", 2)
        self.assertEqual(len(records), 2)
        self.assertEqual(records[0]["id"], 1)
        self.assertEqual(records[1]["id"], 2)

    def test_strict_types(self):
        records = [{"id": 1, "title": "A", "category": "B", "amount": 3, "completed": False}]
        validate_records(records)
        bad = [{"id": 1, "title": "A", "category": "B", "amount": True, "completed": False}]
        with self.assertRaises(ValueError):
            validate_records(bad)

    def test_unknown_id(self):
        records = [{"id": 1, "title": "A", "category": "B", "amount": 3, "completed": False}]
        self.assertFalse(set_completed(records, 99, True))
        self.assertFalse(delete_record(records, 99))
        self.assertEqual(len(records), 1)

    def test_find_case_insensitive(self):
        records = [{"id": 1, "title": "Python", "category": "код", "amount": 1, "completed": False}]
        self.assertEqual(len(find_records(records, "PY")), 1)
        self.assertEqual(len(find_records(records, "py")), 1)

    def test_statistics_two_categories(self):
        records = [
            {"id": 1, "title": "A", "category": "суп", "amount": 4, "completed": False},
            {"id": 2, "title": "B", "category": "салат", "amount": 2, "completed": True},
            {"id": 3, "title": "C", "category": "суп", "amount": 3, "completed": True},
        ]
        stats = statistics(records)
        self.assertEqual(stats["total"], 3)
        self.assertEqual(stats["done"], 2)
        self.assertEqual(stats["not_done"], 1)
        self.assertEqual(stats["amount_sum"], 9)
        self.assertEqual(stats["by_category"]["суп"], 7)
        self.assertEqual(stats["by_category"]["салат"], 2)


if __name__ == "__main__":
    unittest.main()