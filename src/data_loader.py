
from pathlib import Path
import pandas as pd


def load_dataset(file_path):
    """
    Load a CSV dataset with basic file validation.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset file not found: {file_path}"
        )

    if not file_path.is_file():
        raise ValueError("The supplied path is not a file.")

    if file_path.suffix.lower() != ".csv":
        raise ValueError("Only CSV files are supported.")

    try:
        dataset = pd.read_csv(file_path)

    except pd.errors.EmptyDataError:
        raise ValueError("The CSV file is empty.")

    except UnicodeDecodeError:
        raise ValueError("The CSV file encoding is unsupported.")

    return dataset
