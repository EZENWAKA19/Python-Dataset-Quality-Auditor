
import unittest
import pandas as pd

from src.outliers import detect_outliers


class TestOutlierDetection(unittest.TestCase):

    def setUp(self):
        self.dataset = pd.DataFrame({
            "age": [
                20, 22, 24, 25, 26, 27, 28, 30, 32, 150
            ],
            "weight": [
                55, 60, 62, 65, 68, 70, 72, 75, 78, 80
            ]
        })

    def test_numerical_columns(self):
        results = detect_outliers(self.dataset)

        self.assertEqual(
            results["numerical_columns"],
            ["age", "weight"]
        )

    def test_age_outlier_detection(self):
        results = detect_outliers(self.dataset)

        self.assertEqual(
            results["outlier_results"]["age"]["outlier_values"],
            [150]
        )

    def test_weight_has_no_outliers(self):
        results = detect_outliers(self.dataset)

        self.assertEqual(
            results["outlier_results"]["weight"]["outlier_count"],
            0
        )

    def test_outlier_bounds(self):
        results = detect_outliers(self.dataset)

        age_results = results["outlier_results"]["age"]

        self.assertLess(
            age_results["lower_bound"],
            age_results["upper_bound"]
        )

    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            detect_outliers(["invalid"])

    def test_empty_dataset(self):
        with self.assertRaises(ValueError):
            detect_outliers(pd.DataFrame())

    def test_invalid_multiplier_type(self):
        with self.assertRaises(TypeError):
            detect_outliers(self.dataset, multiplier="invalid")

    def test_non_positive_multiplier(self):
        with self.assertRaises(ValueError):
            detect_outliers(self.dataset, multiplier=0)


if __name__ == "__main__":
    unittest.main()
