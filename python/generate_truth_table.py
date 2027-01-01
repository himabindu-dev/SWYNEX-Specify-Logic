
import pandas as pd
from itertools import product
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Generate every possible binary input combination
combinations = list(product([0, 1], repeat=4))

# Store the truth table
truth_table = pd.DataFrame(
    combinations,
    columns=["reset", "enable", "input_a", "input_b"]
)

# Calculate output using the derived Boolean expression
truth_table["output_y"] = (
    (1 - truth_table["reset"])
    * truth_table["enable"]
    * truth_table["input_a"]
    * truth_table["input_b"]
)

# Display truth table
print("COMPLETE DIGITAL CONTROLLER TRUTH TABLE")
print(truth_table.to_string(index=False))

# Save truth table as CSV
output_folder = project_folder / "output"
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "truth-table.csv"
truth_table.to_csv(output_file, index=False)

print("\nTotal combinations:", len(truth_table))
print("Truth table saved at:", output_file)
