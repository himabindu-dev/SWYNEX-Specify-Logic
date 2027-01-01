
# SWYNEX - Specify Logic

## 1. Project Overview

This project implements and verifies a simulated digital controller using Python and Verilog.

The objective is to derive a Boolean logic expression from the supplied practice dataset, generate its truth table, implement the logic in Verilog, and validate the results.

## 2. Tools and Technologies

- Python 3.14.2
- Pandas
- VS Code
- Verilog HDL
- EDA Playground
- Icarus Verilog 12.0

## 3. Project Logic

The digital controller uses four binary inputs:

- reset
- enable
- input_a
- input_b

The output is output_y.

Boolean expression:

Y = NOT(reset) AND enable AND input_a AND input_b

Only when reset = 0 and all three remaining inputs are 1 does the output become 1.

## 4. Implementation Steps

1. Inspected the supplied practice CSV dataset using Python and Pandas.
2. Derived the Boolean relationship from the dataset.
3. Verified the derived expression against all 16 records.
4. Generated a complete 16-row truth table.
5. Implemented the Boolean expression using Verilog.
6. Created a Verilog testbench to simulate all 16 input combinations.
7. Performed additional simulation checks using unknown and high-impedance input values.
8. Created Python validation tests for normal, missing-input, and constraint-violation cases.

## 5. Validation Results

### Python logic verification
- Total records: 16
- Matching records: 16
- Mismatched records: 0

### Verilog simulation
- Normal combinations tested: 16
- Passed: 16
- Failed: 0

### Python input validation
- Normal operation: PASS
- Missing input: PASS
- Constraint violation: PASS

## 6. Assumptions

- All four input signals are binary and active-high.
- Reset is treated as active-high.
- Reset has priority because an asserted reset forces the output to zero.
- The implemented logic is combinational.
- No clock signal is used in the current implementation.

The supplied dataset does not specify synchronous or asynchronous reset timing. Therefore, no clock/reset timing behaviour is claimed or verified.

## 7. Limitations

- The design is a simulated digital controller, not a physical hardware implementation.
- Clocked behaviour has not been implemented.
- Unknown and high-impedance input checks are simulation-level tests.
- The implementation has been verified against the supplied practice dataset and stated assumptions.

## 8. Output Files

- truth-table.csv
- logic-verification.csv
- validation-results.csv

## 9. Conclusion

The digital controller logic was derived, implemented, and simulated successfully.

Python verification matched all 16 supplied records, and Verilog simulation passed all 16 binary input combinations. Additional Python validation tests successfully identified missing and out-of-range inputs.
