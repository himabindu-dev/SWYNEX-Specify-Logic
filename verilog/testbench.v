// Code your testbench here
// or browse Examples
module tb;

reg reset, enable, input_a, input_b;
wire output_y;

integer i;
integer passed;
integer failed;
reg expected_output;

digital_controller dut (
    .reset(reset),
    .enable(enable),
    .input_a(input_a),
    .input_b(input_b),
    .output_y(output_y)
);

initial begin

    passed = 0;
    failed = 0;

    $display("NORMAL OPERATION TESTS");
    $display("----------------------");

    for (i = 0; i < 16; i = i + 1) begin

        {reset, enable, input_a, input_b} = i;

        #10;

        expected_output = (~reset) & enable & input_a & input_b;

        if (output_y === expected_output) begin
            passed = passed + 1;
            $display("PASS: %b %b %b %b | %b",
                     reset, enable, input_a, input_b, output_y);
        end
        else begin
            failed = failed + 1;
            $display("FAIL: %b %b %b %b | %b",
                     reset, enable, input_a, input_b, output_y);
        end

    end

    $display("");
    $display("MISSING INPUT TEST");
    $display("------------------");

    reset = 0;
    enable = 1;
    input_a = 1'bx;
    input_b = 1;
    #10;

    if (output_y === 1'bx)
        $display("PASS: Unknown input detected in output");
    else
        $display("FAIL: Expected unknown output");

    $display("");
    $display("INVALID INPUT TEST");
    $display("------------------");

    reset = 0;
    enable = 1;
    input_a = 1'bz;
    input_b = 1;
    #10;

    if (output_y === 1'bx)
        $display("PASS: High-impedance input detected");
    else
        $display("FAIL: Expected unknown output");

    $display("");
    $display("FINAL SUMMARY");
    $display("Normal tests passed: %0d", passed);
    $display("Normal tests failed: %0d", failed);

    $finish;

end

endmodule