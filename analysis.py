import pandas as pd


DATA_FILE = "data.csv"


def analyze_data(file_path=DATA_FILE):
    """Load a CSV file and print a concise exploratory data analysis."""
    data = pd.read_csv(file_path)

    print(f"Dataset: {file_path}")
    print(f"Rows: {data.shape[0]}")
    print(f"Columns: {data.shape[1]}\n")

    print("Column types:")
    print(data.dtypes.to_string())

    print("\nMissing values:")
    missing = data.isna().sum()
    missing_percent = missing / len(data) * 100
    missing_summary = pd.DataFrame({
        "missing": missing,
        "percent": missing_percent.round(2),
    })
    print(missing_summary.to_string())

    print("\nDuplicate rows:")
    print(data.duplicated().sum())

    numeric = data.select_dtypes(include="number")
    if not numeric.empty:
        print("\nNumerical summary:")
        print(numeric.describe().T.to_string())

        print("\nCorrelations:")
        print(numeric.corr().round(3).to_string())

    categorical = data.select_dtypes(include=["object", "category"])
    if not categorical.empty:
        print("\nCategorical summary:")
        for column in categorical.columns:
            print(f"\n{column}:")
            print(categorical[column].value_counts(dropna=False).head(10).to_string())


if __name__ == "__main__":
    analyze_data()
