
import json
from pathlib import Path
from datetime import datetime


def generate_json_report(audit_results, output_directory):

    if not isinstance(audit_results, dict):
        raise TypeError("Audit results must be a dictionary.")

    if not audit_results:
        raise ValueError("Audit results cannot be empty.")

    output_directory = Path(output_directory)
    output_directory.mkdir(parents=True, exist_ok=True)

    report = {
        "report_metadata": {
            "project": "Python Dataset Quality Auditor",
            "generated_at": datetime.now().isoformat(),
            "report_format": "JSON"
        },
        "audit_results": audit_results
    }

    report_path = output_directory / "dataset_audit_report.json"

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, default=str)

    return report_path


import pandas as pd


def generate_csv_report(audit_results, output_directory):

    if not isinstance(audit_results, dict):
        raise TypeError("Audit results must be a dictionary.")

    if not audit_results:
        raise ValueError("Audit results cannot be empty.")

    output_directory = Path(output_directory)
    output_directory.mkdir(parents=True, exist_ok=True)

    rows = []

    def add_row(section, metric, value):
        rows.append({
            "section": section,
            "metric": metric,
            "value": json.dumps(value, default=str)
            if isinstance(value, (dict, list))
            else value
        })

    inspection = audit_results["dataset_inspection"]

    add_row("dataset_inspection", "total_rows", inspection["total_rows"])
    add_row("dataset_inspection", "total_columns", inspection["total_columns"])
    add_row("dataset_inspection", "memory_usage_bytes", inspection["memory_usage_bytes"])

    missing = audit_results["missing_values"]

    add_row("missing_values", "total_missing_cells", missing["total_missing_cells"])
    add_row("missing_values", "completeness_percentage", missing["completeness_percentage"])

    for column, count in missing["missing_counts"].items():
        add_row("missing_values", f"{column}_missing_count", count)

    duplicates = audit_results["duplicates"]

    add_row("duplicates", "exact_duplicate_count", duplicates["exact_duplicate_count"])

    for column, result in duplicates["identifier_results"].items():
        add_row("duplicates", f"{column}_duplicate_count", result["duplicate_count"])

    schema = audit_results["schema_validation"]

    add_row("schema_validation", "schema_valid", schema["schema_valid"])
    add_row("schema_validation", "missing_columns", schema["missing_columns"])
    add_row("schema_validation", "unexpected_columns", schema["unexpected_columns"])
    add_row("schema_validation", "invalid_datatypes", schema["invalid_datatypes"])

    outliers = audit_results["outlier_detection"]

    for column, result in outliers["outlier_results"].items():
        add_row("outlier_detection", f"{column}_outlier_count", result["outlier_count"])
        add_row("outlier_detection", f"{column}_outlier_values", result["outlier_values"])

    validation = audit_results["value_validation"]

    add_row("value_validation", "total_invalid_values", validation["total_invalid_values"])
    add_row("value_validation", "overall_valid", validation["overall_valid"])

    for column, result in validation["validation_results"].items():
        add_row("value_validation", f"{column}_invalid_count", result["invalid_count"])
        add_row("value_validation", f"{column}_invalid_values", result["invalid_values"])

    report_df = pd.DataFrame(rows)

    report_path = output_directory / "dataset_audit_summary.csv"
    report_df.to_csv(report_path, index=False)

    return report_path


def generate_text_report(audit_results, output_directory):

    if not isinstance(audit_results, dict):
        raise TypeError("Audit results must be a dictionary.")

    if not audit_results:
        raise ValueError("Audit results cannot be empty.")

    output_directory = Path(output_directory)
    output_directory.mkdir(parents=True, exist_ok=True)

    inspection = audit_results["dataset_inspection"]
    missing = audit_results["missing_values"]
    duplicates = audit_results["duplicates"]
    schema = audit_results["schema_validation"]
    outliers = audit_results["outlier_detection"]
    validation = audit_results["value_validation"]

    report_lines = [
        "=" * 65,
        "PYTHON DATASET QUALITY AUDIT REPORT",
        "=" * 65,
        f"Generated at: {datetime.now().isoformat()}",
        "",
        "1. DATASET OVERVIEW",
        "-" * 65,
        f"Total rows: {inspection['total_rows']}",
        f"Total columns: {inspection['total_columns']}",
        f"Memory usage: {inspection['memory_usage_bytes']} bytes",
        "",
        "2. MISSING VALUE ANALYSIS",
        "-" * 65,
        f"Total missing cells: {missing['total_missing_cells']}",
        f"Completeness: {missing['completeness_percentage']:.2f}%",
        "",
        "3. DUPLICATE ANALYSIS",
        "-" * 65,
        f"Exact duplicate records: {duplicates['exact_duplicate_count']}",
        ""
    ]

    for column, result in duplicates["identifier_results"].items():
        report_lines.append(
            f"Repeated {column} occurrences: {result['duplicate_count']}"
        )

    report_lines.extend([
        "",
        "4. SCHEMA VALIDATION",
        "-" * 65,
        f"Schema valid: {schema['schema_valid']}",
        f"Missing columns: {schema['missing_columns']}",
        f"Unexpected columns: {schema['unexpected_columns']}",
        f"Invalid data types: {schema['invalid_datatypes']}",
        "",
        "5. OUTLIER DETECTION",
        "-" * 65
    ])

    for column, result in outliers["outlier_results"].items():
        report_lines.append(
            f"{column}: {result['outlier_count']} outlier(s) "
            f"{result['outlier_values']}"
        )

    report_lines.extend([
        "",
        "6. DATA VALUE VALIDATION",
        "-" * 65,
        f"Total invalid values: {validation['total_invalid_values']}",
        f"Overall valid: {validation['overall_valid']}",
        ""
    ])

    for column, result in validation["validation_results"].items():
        report_lines.append(
            f"{column}: {result['invalid_count']} invalid value(s) "
            f"{result['invalid_values']}"
        )

    report_lines.extend([
        "",
        "=" * 65,
        "END OF REPORT",
        "=" * 65
    ])

    report_path = output_directory / "dataset_audit_report.txt"

    with open(report_path, "w", encoding="utf-8") as file:
        file.write("\n".join(report_lines))

    return report_path
