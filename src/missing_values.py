
import pandas as pd


def analyze_missing_values(dataset):
    """
    Analyse missing values in a pandas DataFrame.

    Parameters
    ----------
    dataset : pandas.DataFrame
        Dataset to analyse.

    Returns
    -------
    dict
        Missing-value counts, percentages and completeness metrics.
    """

    if not isinstance(dataset, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if dataset.empty:
        raise ValueError("Cannot analyse an empty dataset.")

    missing_counts = dataset.isnull().sum()

    missing_percentages = (
        missing_counts / len(dataset)
    ) * 100

    total_cells = dataset.shape[0] * dataset.shape[1]
    total_missing = int(missing_counts.sum())

    completeness = (
        (total_cells - total_missing) / total_cells
    ) * 100

    columns_with_missing = missing_counts[
        missing_counts > 0
    ].index.tolist()

    return {
        "missing_counts": missing_counts.to_dict(),
        "missing_percentages": missing_percentages.to_dict(),
        "columns_with_missing": columns_with_missing,
        "total_missing_cells": total_missing,
        "total_cells": total_cells,
        "completeness_percentage": completeness
    }
