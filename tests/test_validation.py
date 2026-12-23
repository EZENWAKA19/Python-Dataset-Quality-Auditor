
import unittest
import pandas as pd

from src.validation import validate_schema


class TestSchemaValidation(unittest.TestCase):

    def setUp(self):
        self.dataset = pd.DataFrame({
            "patient_id": ["P001", "P002"],
            "age": [25.0, 30.0],
            "gender": ["Female", "Male"]
        })

        self.correct_schema = {
            "patient_id": "object",
            "age": "float64",
            "gender": "object"
        }

    def test_valid_schema(self):
        results = validate_schema(
            self.dataset,
            self.correct_schema
        )

        self.assertTrue(results["schema_valid"])

    def test_missing_columns(self):
        incorrect_schema = {
            "patient_id": "object",
            "age": "float64",
            "gender": "object",
            "hospital": "object"
        }

        results = validate_schema(
            self.dataset,
            incorrect_schema
        )

        self.assertEqual(results["missing_columns"], ["hospital"])

    def test_unexpected_columns(self):
        incorrect_schema = {
            "patient_id": "object",
            "age": "float64"
        }

        results = validate_schema(
            self.dataset,
            incorrect_schema
        )

        self.assertEqual(results["unexpected_columns"], ["gender"])

    def test_invalid_data_types(self):
        incorrect_schema = {
            "patient_id": "int64",
            "age": "float64",
            "gender": "object"
        }

        results = validate_schema(
            self.dataset,
            incorrect_schema
        )

        self.assertIn("patient_id", results["invalid_datatypes"])
        self.assertFalse(results["schema_valid"])

    def test_invalid_dataset(self):
        with self.assertRaises(TypeError):
            validate_schema(["invalid"], self.correct_schema)

    def test_invalid_schema_type(self):
        with self.assertRaises(TypeError):
            validate_schema(self.dataset, ["invalid"])

    def test_empty_schema(self):
        with self.assertRaises(ValueError):
            validate_schema(self.dataset, {})


if __name__ == "__main__":
    unittest.main()
