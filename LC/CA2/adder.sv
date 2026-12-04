module adder_1_bit (
    input  logic a, b, carry_in,
    output logic sum, carry_out
);
    assign sum       = a ^ b ^ carry_in;
    assign carry_out = (a & b) | (carry_in & (a ^ b));
endmodule

module adder_4_bit (
    input  logic [3:0] a, b,
    input  logic carry_in,
    output logic [3:0] sum,
    output logic carry_out
);
    wire [4:0] c;
    assign c[0] = carry_in;
    assign carry_out = c[4];

    genvar i;
    generate
        for (i = 0; i < 4; i = i + 1) begin : gen_bit
            adder_1_bit fa (
                .a(a[i]), .b(b[i]), .carry_in(c[i]),
                .sum(sum[i]), .carry_out(c[i+1])
            );
        end
    endgenerate
endmodule

module adder_16_bit (
    input  logic [15:0] a, b,
    input  logic carry_in,
    output logic [15:0] sum,
    output logic carry_out
);
    wire [4:0] c;
    assign c[0] = carry_in;
    assign carry_out = c[4];

    genvar i;
    generate
        for (i = 0; i < 4; i = i + 1) begin : gen_word
            adder_4_bit fa4 (
                .a(a[4*i +: 4]),
                .b(b[4*i +: 4]),
                .carry_in(c[i]),
                .sum(sum[4*i +: 4]),
                .carry_out(c[i+1])
            );
        end
    endgenerate
endmodule
