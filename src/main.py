
from pathlib import Path

from src.data_loader import load_dataset
from src.inspector import inspect_dataset
from src.missing_values import analyze_missing_values
from src.duplicates import analyze_duplicates
from src.validation import validate_schema
from src.outliers import detect_outliers
from src.value_validation import validate_data_values

from src.report_generator import (
    generate_json_report,
    generate_csv_report,
    generate_text_report
)


def run_dataset_audit(
    dataset_path,
    expected_schema,
    validation_rules,
    identifier_columns=None,
    output_directory=None
):
    """
    Run a complete dataset quality audit and generate reports.
    """

    if output_directory is None:
        output_directory = (
            Path(__file__).resolve().parent
            / "results"
            / "reports"
        )

    output_directory = Path(output_directory)

    # 1. Load dataset
    dataset = load_dataset(dataset_path)

    # 2. Dataset inspection
    inspection = inspect_dataset(dataset)

    # 3. Missing value analysis
    missing = analyze_missing_values(dataset)

    # 4. Duplicate analysis
    duplicates = analyze_duplicates(
        dataset,
        identifier_columns=identifier_columns
    )

    # 5. Schema validation
    schema = validate_schema(
        dataset,
        expected_schema
    )

    # 6. Outlier detection
    outliers = detect_outliers(dataset)

    # 7. Data value validation
    value_validation = validate_data_values(
        dataset,
        validation_rules
    )

    # 8. Assemble audit results
    audit_results = {
        "dataset_inspection": inspection,
        "missing_values": missing,
        "duplicates": {
            "exact_duplicate_count": duplicates["exact_duplicate_count"],
            "exact_duplicate_records": (
                duplicates["exact_duplicate_records"]
                .to_dict(orient="records")
            ),
            "identifier_results": duplicates["identifier_results"]
        },
        "schema_validation": schema,
        "outlier_detection": outliers,
        "value_validation": value_validation
    }

    # 9. Generate reports
    json_path = generate_json_report(
        audit_results,
        output_directory
    )

    csv_path = generate_csv_report(
        audit_results,
        output_directory
    )

    text_path = generate_text_report(
        audit_results,
        output_directory
    )

    return {
        "audit_results": audit_results,
        "report_paths": {
            "json": json_path,
            "csv": csv_path,
            "text": text_path
        }
    }
