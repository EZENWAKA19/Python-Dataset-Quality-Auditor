
import pandas as pd


def analyze_duplicates(dataset, identifier_columns=None):
    """
    Detect exact duplicate records and repeated identifiers.

    Parameters
    ----------
    dataset : pandas.DataFrame
        Dataset to analyse.
    identifier_columns : list, optional
        Columns to inspect for repeated identifier values.

    Returns
    -------
    dict
        Duplicate record and identifier analysis.
    """

    if not isinstance(dataset, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if dataset.empty:
        raise ValueError("Cannot analyse an empty dataset.")

    if identifier_columns is None:
        identifier_columns = []

    if not isinstance(identifier_columns, list):
        raise TypeError("identifier_columns must be a list.")

    for column in identifier_columns:
        if column not in dataset.columns:
            raise ValueError(f"Column not found: {column}")

    exact_duplicate_mask = dataset.duplicated(keep=False)
    exact_duplicate_records = dataset[
        exact_duplicate_mask
    ].copy()

    identifier_results = {}

    for column in identifier_columns:
        duplicate_mask = dataset[column].duplicated(keep=False)
        duplicate_values = dataset.loc[
            duplicate_mask, column
        ].value_counts(dropna=False).to_dict()

        identifier_results[column] = {
            "duplicate_count": int(
                dataset[column].duplicated().sum()
            ),
            "duplicate_values": duplicate_values,
            "duplicate_records": dataset.loc[
                duplicate_mask
            ].to_dict(orient="records")
        }

    return {
        "exact_duplicate_count": int(
            dataset.duplicated().sum()
        ),
        "exact_duplicate_records": exact_duplicate_records,
        "identifier_results": identifier_results
    }
