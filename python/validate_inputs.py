
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

# Function to validate one input record
def validate_record(reset, enable, input_a, input_b):

    values = {
        "reset": reset,
        "enable": enable,
        "input_a": input_a,
        "input_b": input_b
    }

    # Check for missing inputs
    for name, value in values.items():
        if pd.isna(value):
            return "REJECTED: Missing " + name, None

    # Check whether all inputs are binary
    for name, value in values.items():
        if value not in [0, 1]:
            return "REJECTED: Invalid " + name, None

    # Calculate output for valid inputs
    output = (1 - reset) * enable * input_a * input_b

    return "ACCEPTED", output


# Three validation cases
test_cases = [
    {
        "test_id": "V01",
        "test_case": "Normal operation",
        "inputs": (0, 1, 1, 1),
        "expected": "ACCEPTED, output = 1"
    },
    {
        "test_id": "V02",
        "test_case": "Missing input",
        "inputs": (0, 1, None, 1),
        "expected": "REJECTED: Missing input_a"
    },
    {
        "test_id": "V03",
        "test_case": "Constraint violation",
        "inputs": (0, 1, 2, 1),
        "expected": "REJECTED: Invalid input_a"
    }
]

results = []

for test in test_cases:

    status, output = validate_record(*test["inputs"])

    if output is None:
        observed = status
    else:
        observed = status + ", output = " + str(output)

    passed = observed == test["expected"]

    results.append({
        "test_id": test["test_id"],
        "test_case": test["test_case"],
        "expected": test["expected"],
        "observed": observed,
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": "Python validation execution"
    })

# Display validation results
result_df = pd.DataFrame(results)

print("INPUT VALIDATION RESULTS")
print(result_df.to_string(index=False))

# Save results
output_folder = project_folder / "output"
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "validation-results.csv"
result_df.to_csv(output_file, index=False)

print("\nValidation results saved:", output_file)
