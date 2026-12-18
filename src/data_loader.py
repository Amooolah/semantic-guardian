
import pandas as pd
from pathlib import Path


def load_data():
    """
    Load the survey dataset from the raw data folder.
    """

    project_root = Path(__file__).resolve().parent.parent
    file_path = project_root / "data" / "raw" / "survey_sample.csv"

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    return df


def inspect_data(df):
    """
    Display basic information about the dataset.
    """

    print("\nDATASET OVERVIEW")
    print("=" * 40)

    print("Number of rows:", df.shape[0])
    print("Number of columns:", df.shape[1])

    print("\nCOLUMN NAMES")
    print(df.columns.tolist())

    print("\nMISSING VALUES")
    print(df.isnull().sum())

    print("\nDUPLICATE ROWS")
    print(df.duplicated().sum())

    print("\nDATA TYPES")
    print(df.dtypes)

    print("\nDATA PREVIEW")
    print(df.head())


if __name__ == "__main__":

    data = load_data()

    inspect_data(data)
