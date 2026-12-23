
import pandas as pd


def validate_schema(dataset, expected_schema):
    """
    Validate dataset columns and data types against an expected schema.

    Parameters
    ----------
    dataset : pandas.DataFrame
        Dataset to validate.
    expected_schema : dict
        Dictionary mapping column names to expected data types.

    Returns
    -------
    dict
        Schema validation results.
    """

    if not isinstance(dataset, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if not isinstance(expected_schema, dict):
        raise TypeError("Expected schema must be a dictionary.")

    if not expected_schema:
        raise ValueError("Expected schema cannot be empty.")

    expected_columns = set(expected_schema.keys())
    actual_columns = set(dataset.columns)

    missing_columns = sorted(
        expected_columns - actual_columns
    )

    unexpected_columns = sorted(
        actual_columns - expected_columns
    )

    datatype_results = {}

    for column, expected_type in expected_schema.items():

        if column not in dataset.columns:
            continue

        actual_type = str(dataset[column].dtype)

        datatype_results[column] = {
            "expected_type": expected_type,
            "actual_type": actual_type,
            "matches": actual_type == expected_type
        }

    invalid_datatypes = [
        column
        for column, result in datatype_results.items()
        if not result["matches"]
    ]

    return {
        "missing_columns": missing_columns,
        "unexpected_columns": unexpected_columns,
        "datatype_results": datatype_results,
        "invalid_datatypes": invalid_datatypes,
        "schema_valid": (
            len(missing_columns) == 0
            and len(unexpected_columns) == 0
            and len(invalid_datatypes) == 0
        )
    }
