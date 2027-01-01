
import pandas as pd
from pathlib import Path

# Find the main project folder
project_folder = Path(__file__).resolve().parent.parent

# Locate the practice CSV file
file_path = project_folder / "input" / "practice-data.csv"

# Read the CSV file
data = pd.read_csv(file_path)

# Display the dataset
print("SWYNEX PRACTICE DATA")
print(data.to_string(index=False))

# Display the number of rows and columns
print("\nDATASET SHAPE")
print(data.shape)

# Display column names
print("\nCOLUMN NAMES")
print(data.columns.tolist())

# Display data types
print("\nDATA TYPES")
print(data.dtypes)

# Check for missing values
print("\nMISSING VALUES")
print(data.isnull().sum())

# Check unique values in binary columns
print("\nUNIQUE INPUT VALUES")
binary_columns = ["reset", "enable", "input_a", "input_b", "expected_output"]

for column in binary_columns:
    print(column, ":", sorted(data[column].dropna().unique()))