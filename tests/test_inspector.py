
import unittest
import pandas as pd

from src.inspector import inspect_dataset


class TestDatasetInspector(unittest.TestCase):

    def setUp(self):
        self.dataset = pd.DataFrame({
            "patient_id": ["P001", "P002", "P003"],
            "age": [25, 30, 35],
            "gender": ["Female", "Male", "Female"]
        })

    def test_dataset_dimensions(self):
        results = inspect_dataset(self.dataset)

        self.assertEqual(results["total_rows"], 3)
        self.assertEqual(results["total_columns"], 3)

    def test_column_names(self):
        results = inspect_dataset(self.dataset)

        self.assertEqual(
            results["column_names"],
            ["patient_id", "age", "gender"]
        )

    def test_data_types(self):
        results = inspect_dataset(self.dataset)

        self.assertEqual(results["data_types"]["age"], "int64")
        self.assertEqual(results["data_types"]["gender"], "object")

    def test_unique_values(self):
        results = inspect_dataset(self.dataset)

        self.assertEqual(results["unique_values"]["gender"], 2)

    def test_empty_columns(self):
        dataset = self.dataset.copy()
        dataset["empty_column"] = None

        results = inspect_dataset(dataset)

        self.assertIn("empty_column", results["empty_columns"])

    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            inspect_dataset(["not", "a", "dataframe"])


if __name__ == "__main__":
    unittest.main()
