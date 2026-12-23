
import unittest
import tempfile
import json
import pandas as pd
from pathlib import Path

from src.report_generator import (
    generate_json_report,
    generate_csv_report,
    generate_text_report
)


class TestReportGeneration(unittest.TestCase):

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.output_directory = Path(self.temp_directory.name)

        self.audit_results = {
            "dataset_inspection": {
                "total_rows": 3,
                "total_columns": 2,
                "memory_usage_bytes": 500
            },
            "missing_values": {
                "total_missing_cells": 1,
                "completeness_percentage": 83.33,
                "missing_counts": {
                    "age": 1
                }
            },
            "duplicates": {
                "exact_duplicate_count": 0,
                "identifier_results": {}
            },
            "schema_validation": {
                "schema_valid": True,
                "missing_columns": [],
                "unexpected_columns": [],
                "invalid_datatypes": []
            },
            "outlier_detection": {
                "outlier_results": {
                    "age": {
                        "outlier_count": 1,
                        "outlier_values": [150]
                    }
                }
            },
            "value_validation": {
                "total_invalid_values": 1,
                "overall_valid": False,
                "validation_results": {
                    "age": {
                        "invalid_count": 1,
                        "invalid_values": [150]
                    }
                }
            }
        }

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_json_report_generation(self):
        report_path = generate_json_report(
            self.audit_results,
            self.output_directory
        )

        self.assertTrue(report_path.exists())

        with open(report_path, "r", encoding="utf-8") as file:
            report = json.load(file)

        self.assertIn("audit_results", report)
        self.assertEqual(
            report["audit_results"]["missing_values"]["total_missing_cells"],
            1
        )

    def test_csv_report_generation(self):
        report_path = generate_csv_report(
            self.audit_results,
            self.output_directory
        )

        self.assertTrue(report_path.exists())

        report = pd.read_csv(report_path)

        self.assertIn("section", report.columns)
        self.assertIn("metric", report.columns)
        self.assertIn("value", report.columns)

        self.assertGreater(len(report), 0)

    def test_text_report_generation(self):
        report_path = generate_text_report(
            self.audit_results,
            self.output_directory
        )

        self.assertTrue(report_path.exists())

        with open(report_path, "r", encoding="utf-8") as file:
            report = file.read()

        self.assertIn("PYTHON DATASET QUALITY AUDIT REPORT", report)
        self.assertIn("Total missing cells: 1", report)
        self.assertIn("END OF REPORT", report)

    def test_invalid_json_input(self):
        with self.assertRaises(TypeError):
            generate_json_report([], self.output_directory)

    def test_invalid_csv_input(self):
        with self.assertRaises(TypeError):
            generate_csv_report([], self.output_directory)

    def test_invalid_text_input(self):
        with self.assertRaises(TypeError):
            generate_text_report([], self.output_directory)


if __name__ == "__main__":
    unittest.main()
