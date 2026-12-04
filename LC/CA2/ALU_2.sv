`include "adder.sv"

module ALU (
    input  logic [15:0] M, N,
    input  logic carry_in,
    input  logic [2:0] opcodes,
    output logic [15:0] W,
    output logic zer, neg, grt, ovf, carry_out
);
    logic [15:0] a1, b1, sum1;
    logic        cin1, cout1;
    wire  [15:0] sum2;
    wire         cout2;

    wire [15:0] n_div4  = {{2{N[15]}}, N[15:2]};
    wire [15:0] n_div16 = {{4{N[15]}}, N[15:4]};

    adder_16_bit alu_adder_1 (
        .a(a1), .b(b1), .carry_in(cin1),
        .sum(sum1), .carry_out(cout1)
    );

    adder_16_bit alu_adder_2 (
        .a(M), .b(sum1), .carry_in(1'b0),
        .sum(sum2), .carry_out(cout2)
    );

    always @(*) begin
        a1   = 16'b0;
        b1   = 16'b0;
        cin1 = 1'b0;

        case (opcodes)
            3'b000: begin
                a1 = M;
                b1 = N;
                cin1 = carry_in;
            end
            3'b001: begin
                a1 = n_div4;
                b1 = ~n_div16;
                cin1 = 1'b1; 
            end
            3'b010: begin
                a1 = M;
                cin1 = 1'b1; 
            end
            3'b011: begin
                a1 = M << 1;
                b1 = M;
            end
            default: ;
        endcase
    end

    always @(*) begin
        W         = 16'b0;
        carry_out = 1'b0;
        ovf       = 1'b0;

        case (opcodes)
            3'b000: begin
                W = sum1;
                carry_out = cout1;
                ovf = ((M[15] == N[15]) && (sum1[15] != M[15])) ||
                      (carry_in && (M == 16'h7FFF) && (N == 16'h0000)) ||
                      (carry_in && (M == 16'h0000) && (N == 16'h7FFF));
            end
            3'b001: begin
                W = sum2;
                carry_out = cout2;
                ovf = (M[15] == sum1[15]) && (sum2[15] != M[15]);
            end
            3'b010: begin
                W = sum1;
                carry_out = cout1;
                ovf = (M == 16'h7FFF);
            end
            3'b011: begin
                W = sum1;
                carry_out = cout1;
                ovf = M[15] ? (M < 16'hD556) : (M > 16'd10922);
            end
            3'b100: W = M & N;
            3'b101: W = M | N;
            3'b110: W = ~M;
            3'b111: W = 16'b0;
            default: W = 16'b0;
        endcase

        zer = (W == 16'b0);
        neg = W[15];
        grt = (M[15] != N[15]) ? ~M[15] : (M > N);
    end
endmodule
