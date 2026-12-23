
import unittest
import pandas as pd

from src.missing_values import analyze_missing_values


class TestMissingValueAnalysis(unittest.TestCase):

    def setUp(self):
        self.dataset = pd.DataFrame({
            "name": ["Alice", "Bob", None, "David"],
            "age": [25, None, 35, 40],
            "weight": [60, 70, 80, 90]
        })

    def test_missing_counts(self):
        results = analyze_missing_values(self.dataset)

        self.assertEqual(results["missing_counts"]["name"], 1)
        self.assertEqual(results["missing_counts"]["age"], 1)
        self.assertEqual(results["missing_counts"]["weight"], 0)

    def test_total_missing_cells(self):
        results = analyze_missing_values(self.dataset)

        self.assertEqual(results["total_missing_cells"], 2)

    def test_total_cells(self):
        results = analyze_missing_values(self.dataset)

        self.assertEqual(results["total_cells"], 12)

    def test_completeness_percentage(self):
        results = analyze_missing_values(self.dataset)

        self.assertAlmostEqual(
            results["completeness_percentage"],
            83.3333333333,
            places=6
        )

    def test_columns_with_missing_values(self):
        results = analyze_missing_values(self.dataset)

        self.assertEqual(
            results["columns_with_missing"],
            ["name", "age"]
        )

    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            analyze_missing_values(["invalid"])

    def test_empty_dataset(self):
        with self.assertRaises(ValueError):
            analyze_missing_values(pd.DataFrame())


if __name__ == "__main__":
    unittest.main()
