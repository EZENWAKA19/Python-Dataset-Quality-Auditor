
import unittest
import pandas as pd

from src.value_validation import validate_data_values


class TestDataValueValidation(unittest.TestCase):

    def setUp(self):
        self.dataset = pd.DataFrame({
            "age": [25, 30, 150, 40],
            "gender": ["Female", "Male", "Unknown", "Female"],
            "weight": [60, 70, 80, 90]
        })

        self.rules = {
            "age": {"min": 0, "max": 120},
            "gender": {
                "allowed_values": ["Male", "Female"]
            },
            "weight": {"min": 1, "max": 300}
        }

    def test_age_range_validation(self):
        results = validate_data_values(
            self.dataset,
            self.rules
        )

        self.assertEqual(
            results["validation_results"]["age"]["invalid_values"],
            [150]
        )

    def test_categorical_validation(self):
        results = validate_data_values(
            self.dataset,
            self.rules
        )

        self.assertEqual(
            results["validation_results"]["gender"]["invalid_values"],
            ["Unknown"]
        )

    def test_valid_weight_values(self):
        results = validate_data_values(
            self.dataset,
            self.rules
        )

        self.assertTrue(
            results["validation_results"]["weight"]["is_valid"]
        )

    def test_total_invalid_values(self):
        results = validate_data_values(
            self.dataset,
            self.rules
        )

        self.assertEqual(results["total_invalid_values"], 2)

    def test_overall_validation_status(self):
        results = validate_data_values(
            self.dataset,
            self.rules
        )

        self.assertFalse(results["overall_valid"])

    def test_invalid_dataset(self):
        with self.assertRaises(TypeError):
            validate_data_values(["invalid"], self.rules)

    def test_empty_dataset(self):
        with self.assertRaises(ValueError):
            validate_data_values(pd.DataFrame(), self.rules)

    def test_invalid_rules_type(self):
        with self.assertRaises(TypeError):
            validate_data_values(self.dataset, ["invalid"])

    def test_empty_rules(self):
        with self.assertRaises(ValueError):
            validate_data_values(self.dataset, {})

    def test_missing_column(self):
        with self.assertRaises(ValueError):
            validate_data_values(
                self.dataset,
                {"unknown_column": {"min": 0}}
            )

    def test_invalid_allowed_values_type(self):
        invalid_rules = {
            "gender": {"allowed_values": "Male"}
        }

        with self.assertRaises(TypeError):
            validate_data_values(self.dataset, invalid_rules)


if __name__ == "__main__":
    unittest.main()
