import pandas as pd


def inspect_dataset(dataset):
    """
    Examine the structural characteristics of a dataset.

    Parameters
    ----------
    dataset : pandas.DataFrame
        Dataset to inspect.

    Returns
    -------
    dict
        Summary of the dataset structure.
    """

    if not isinstance(dataset, pd.DataFrame):
        raise TypeError(
            "Input must be a pandas DataFrame."
        )

    inspection = {
        "total_rows": len(dataset),
        "total_columns": len(dataset.columns),
        "column_names": dataset.columns.tolist(),
        "data_types": {
            column: str(dtype)
            for column, dtype in dataset.dtypes.items()
        },
        "memory_usage_bytes": int(
            dataset.memory_usage(deep=True).sum()
        ),
        "unique_values": {
            column: int(dataset[column].nunique())
            for column in dataset.columns
        },
        "empty_columns": [
            column
            for column in dataset.columns
            if dataset[column].isna().all()
        ]
    }

    return inspection
