
import pandas as pd


def validate_data_values(dataset, validation_rules):

    if not isinstance(dataset, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if dataset.empty:
        raise ValueError("Cannot validate an empty dataset.")

    if not isinstance(validation_rules, dict):
        raise TypeError("Validation rules must be a dictionary.")

    if not validation_rules:
        raise ValueError("Validation rules cannot be empty.")

    validation_results = {}

    for column, rules in validation_rules.items():

        if column not in dataset.columns:
            raise ValueError(f"Column not found: {column}")

        if not isinstance(rules, dict):
            raise TypeError(
                f"Rules for {column} must be a dictionary."
            )

        invalid_mask = pd.Series(False, index=dataset.index)

        # Numerical range validation
        if "min" in rules:
            invalid_mask |= (
                dataset[column].notna()
                & (dataset[column] < rules["min"])
            )

        if "max" in rules:
            invalid_mask |= (
                dataset[column].notna()
                & (dataset[column] > rules["max"])
            )

        # Allowed categorical values
        if "allowed_values" in rules:
            allowed_values = rules["allowed_values"]

            if not isinstance(allowed_values, list):
                raise TypeError(
                    f"allowed_values for {column} must be a list."
                )

            invalid_mask |= (
                dataset[column].notna()
                & ~dataset[column].isin(allowed_values)
            )

        invalid_records = dataset.loc[invalid_mask, [column]]

        validation_results[column] = {
            "invalid_count": int(invalid_mask.sum()),
            "invalid_rows": invalid_records.index.tolist(),
            "invalid_values": invalid_records[column].tolist(),
            "is_valid": not bool(invalid_mask.any())
        }

    return {
        "validation_results": validation_results,
        "total_invalid_values": sum(
            result["invalid_count"]
            for result in validation_results.values()
        ),
        "overall_valid": all(
            result["is_valid"]
            for result in validation_results.values()
        )
    }
