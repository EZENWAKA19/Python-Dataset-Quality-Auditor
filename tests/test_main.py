
import unittest
import tempfile
from pathlib import Path
import pandas as pd

from src.main import run_dataset_audit


class TestIntegratedDatasetAudit(unittest.TestCase):

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.test_directory = Path(self.temp_directory.name)

        self.dataset_path = self.test_directory / "test_dataset.csv"
        self.output_directory = self.test_directory / "reports"

        dataset = pd.DataFrame({
            "patient_id": ["P001", "P002", "P003", "P004"],
            "age": [25, 35, 45, 150],
            "weight_kg": [60.0, 70.0, 80.0, 75.0],
            "gender": ["Male", "Female", "Male", "Unknown"]
        })

        dataset.to_csv(self.dataset_path, index=False)

        self.expected_schema = {
            "patient_id": "object",
            "age": "int64",
            "weight_kg": "float64",
            "gender": "object"
        }

        self.validation_rules = {
            "age": {"min": 0, "max": 120},
            "weight_kg": {"min": 1, "max": 300},
            "gender": {
                "allowed_values": ["Male", "Female"]
            }
        }

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_complete_audit_returns_all_sections(self):
        result = run_dataset_audit(
            self.dataset_path,
            self.expected_schema,
            self.validation_rules,
            identifier_columns=["patient_id"],
            output_directory=self.output_directory
        )

        expected_sections = {
            "dataset_inspection",
            "missing_values",
            "duplicates",
            "schema_validation",
            "outlier_detection",
            "value_validation"
        }

        self.assertEqual(
            set(result["audit_results"].keys()),
            expected_sections
        )

    def test_audit_generates_all_report_formats(self):
        result = run_dataset_audit(
            self.dataset_path,
            self.expected_schema,
            self.validation_rules,
            identifier_columns=["patient_id"],
            output_directory=self.output_directory
        )

        report_paths = result["report_paths"]

        self.assertEqual(set(report_paths.keys()), {
            "json", "csv", "text"
        })

        for report_path in report_paths.values():
            self.assertTrue(Path(report_path).exists())
            self.assertGreater(Path(report_path).stat().st_size, 0)

    def test_missing_dataset_raises_error(self):
        with self.assertRaises(FileNotFoundError):
            run_dataset_audit(
                self.test_directory / "missing.csv",
                self.expected_schema,
                self.validation_rules,
                output_directory=self.output_directory
            )

    def test_invalid_schema_raises_error(self):
        with self.assertRaises(TypeError):
            run_dataset_audit(
                self.dataset_path,
                [],
                self.validation_rules,
                output_directory=self.output_directory
            )

    def test_invalid_validation_rules_raise_error(self):
        with self.assertRaises(TypeError):
            run_dataset_audit(
                self.dataset_path,
                self.expected_schema,
                [],
                output_directory=self.output_directory
            )

    def test_invalid_identifier_column_raises_error(self):
        with self.assertRaises(ValueError):
            run_dataset_audit(
                self.dataset_path,
                self.expected_schema,
                self.validation_rules,
                identifier_columns=["unknown_id"],
                output_directory=self.output_directory
            )


if __name__ == "__main__":
    unittest.main()
