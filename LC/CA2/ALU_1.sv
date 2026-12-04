module ALU_1 (
    input  logic [15:0] M, N,
    input  logic carry_in,
    input  logic [2:0]  opcodes,
    output logic [15:0] W,
    output logic zer, neg, grt, ovf, carry_out
);
    logic [15:0] abs_n, div5_mag, approx_n, shifted_m;
    logic [16:0] sum17;
    logic [17:0] wide_result;

    always @(*) begin
        W = 16'b0;
        carry_out   = 1'b0;
        ovf = 1'b0;
        abs_n = 16'b0;
        div5_mag = 16'b0;
        approx_n = 16'b0;
        shifted_m = 16'b0;
        sum17 = 17'b0;
        wide_result = 18'b0;

        case (opcodes)
            3'b000: begin 
                sum17 = {1'b0, M} + {1'b0, N} + carry_in;
                W = sum17[15:0];
                carry_out = sum17[16];
                wide_result = {{2{M[15]}}, M}
                            + {{2{N[15]}}, N}
                            + {17'b0, carry_in};
            end

            3'b001: begin 
                abs_n = N[15] ? (~N + 16'd1) : N;
                div5_mag = (abs_n >> 2) - (abs_n >> 4);
                approx_n = N[15] ? (~div5_mag + 16'd1) : div5_mag;

                sum17 = {1'b0, M} + {1'b0, approx_n};
                W = sum17[15:0];
                carry_out = sum17[16];
                wide_result = {{2{M[15]}}, M}
                            + {{2{approx_n[15]}}, approx_n};
            end

            3'b010: begin 
                sum17 = {1'b0, M} + 17'd1;
                W = sum17[15:0];
                carry_out = sum17[16];
                wide_result = {{2{M[15]}}, M} + 18'd1;
            end

            3'b011: begin 
                shifted_m = M << 1;
                sum17 = {1'b0, shifted_m} + {1'b0, M};
                W = sum17[15:0];
                carry_out = sum17[16];
                wide_result = ({{2{M[15]}}, M} << 1)
                            + {{2{M[15]}}, M};
            end

            3'b100: W = M & N;
            3'b101: W = M | N;
            3'b110: W = ~M;
            3'b111: W = 16'b0;
            default: W = 16'b0;
        endcase

        if (opcodes <= 3'b011)
            ovf = (wide_result[17:16] != {2{W[15]}});

        zer = (W == 16'b0);
        neg = W[15];
        grt = (M[15] != N[15]) ? ~M[15] : (M > N);
    end
endmodule
