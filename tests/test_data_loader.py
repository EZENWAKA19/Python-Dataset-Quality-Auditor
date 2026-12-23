
import unittest
import tempfile
from pathlib import Path
import pandas as pd

from src.data_loader import load_dataset


class TestDataLoader(unittest.TestCase):

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.test_directory = Path(self.temp_directory.name)

        self.csv_path = self.test_directory / "sample.csv"

        sample_data = {
            "name": ["Alice", "Bob", "Charlie"],
            "age": [25, 30, 35]
        }

        pd.DataFrame(sample_data).to_csv(
            self.csv_path,
            index=False
        )

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_load_valid_csv(self):
        dataset = load_dataset(self.csv_path)

        self.assertEqual(dataset.shape, (3, 2))
        self.assertEqual(
            dataset.columns.tolist(),
            ["name", "age"]
        )

    def test_missing_file(self):
        missing_path = self.test_directory / "missing.csv"

        with self.assertRaises(FileNotFoundError):
            load_dataset(missing_path)

    def test_unsupported_file_format(self):
        unsupported_path = self.test_directory / "sample.txt"
        unsupported_path.write_text("sample content")

        with self.assertRaises(ValueError):
            load_dataset(unsupported_path)

    def test_empty_csv(self):
        empty_path = self.test_directory / "empty.csv"
        empty_path.write_text("")

        with self.assertRaises(ValueError):
            load_dataset(empty_path)


if __name__ == "__main__":
    unittest.main()
