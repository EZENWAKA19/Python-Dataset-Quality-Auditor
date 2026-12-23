
import pandas as pd


def detect_outliers(dataset, multiplier=1.5):
    """
    Detect numerical outliers using the Interquartile Range method.

    Parameters
    ----------
    dataset : pandas.DataFrame
        Dataset to analyse.
    multiplier : float
        IQR multiplier used to calculate outlier boundaries.

    Returns
    -------
    dict
        Outlier statistics and detected observations per numerical column.
    """

    if not isinstance(dataset, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if dataset.empty:
        raise ValueError("Cannot analyse an empty dataset.")

    if not isinstance(multiplier, (int, float)):
        raise TypeError("Multiplier must be numeric.")

    if multiplier <= 0:
        raise ValueError("Multiplier must be greater than zero.")

    numerical_columns = dataset.select_dtypes(
        include="number"
    ).columns.tolist()

    if not numerical_columns:
        raise ValueError("Dataset contains no numerical columns.")

    outlier_results = {}

    for column in numerical_columns:

        values = dataset[column].dropna()

        if values.empty:
            continue

        q1 = values.quantile(0.25)
        q3 = values.quantile(0.75)

        iqr = q3 - q1

        lower_bound = q1 - multiplier * iqr
        upper_bound = q3 + multiplier * iqr

        outlier_mask = (
            (dataset[column] < lower_bound)
            | (dataset[column] > upper_bound)
        )

        outlier_values = dataset.loc[
            outlier_mask, column
        ].dropna().tolist()

        outlier_results[column] = {
            "q1": float(q1),
            "q3": float(q3),
            "iqr": float(iqr),
            "lower_bound": float(lower_bound),
            "upper_bound": float(upper_bound),
            "outlier_count": len(outlier_values),
            "outlier_percentage": (
                len(outlier_values) / len(values)
            ) * 100,
            "outlier_values": outlier_values
        }

    return {
        "numerical_columns": numerical_columns,
        "outlier_results": outlier_results
    }
