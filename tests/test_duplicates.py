
import unittest
import pandas as pd

from src.duplicates import analyze_duplicates


class TestDuplicateAnalysis(unittest.TestCase):

    def setUp(self):
        self.dataset = pd.DataFrame({
            "patient_id": ["P001", "P002", "P002", "P003"],
            "age": [25, 30, 31, 40],
            "gender": ["Female", "Male", "Unknown", "Female"]
        })

    def test_exact_duplicate_count(self):
        results = analyze_duplicates(self.dataset)

        self.assertEqual(results["exact_duplicate_count"], 0)

    def test_repeated_identifier_count(self):
        results = analyze_duplicates(
            self.dataset,
            identifier_columns=["patient_id"]
        )

        self.assertEqual(
            results["identifier_results"]["patient_id"]["duplicate_count"],
            1
        )

    def test_repeated_identifier_values(self):
        results = analyze_duplicates(
            self.dataset,
            identifier_columns=["patient_id"]
        )

        self.assertEqual(
            results["identifier_results"]["patient_id"]["duplicate_values"],
            {"P002": 2}
        )

    def test_duplicate_records(self):
        results = analyze_duplicates(
            self.dataset,
            identifier_columns=["patient_id"]
        )

        records = results["identifier_results"]["patient_id"]["duplicate_records"]

        self.assertEqual(len(records), 2)

    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            analyze_duplicates(["invalid"])

    def test_invalid_identifier_column(self):
        with self.assertRaises(ValueError):
            analyze_duplicates(
                self.dataset,
                identifier_columns=["unknown"]
            )

    def test_empty_dataset(self):
        with self.assertRaises(ValueError):
            analyze_duplicates(pd.DataFrame())


if __name__ == "__main__":
    unittest.main()
