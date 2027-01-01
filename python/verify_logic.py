
import pandas as pd
from pathlib import Path

# Find the project directory
project_folder = Path(__file__).resolve().parent.parent

# Read the original practice data
input_file = project_folder / "input" / "practice-data.csv"
data = pd.read_csv(input_file)

# Calculate output using our Boolean expression
data["calculated_output"] = (
    (1 - data["reset"])
    * data["enable"]
    * data["input_a"]
    * data["input_b"]
)

# Compare calculated output with supplied expected output
data["match"] = (
    data["calculated_output"] == data["expected_output"]
)

# Display verification results
print("SWYNEX LOGIC VERIFICATION")
print(data.to_string(index=False))

# Count matching and mismatching records
total = len(data)
matched = data["match"].sum()
mismatched = total - matched

print("\nVERIFICATION SUMMARY")
print("Total records:", total)
print("Matched records:", matched)
print("Mismatched records:", mismatched)

# Save verification results
output_folder = project_folder / "output"
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "logic-verification.csv"
data.to_csv(output_file, index=False)

print("\nVerification file saved:", output_file)
