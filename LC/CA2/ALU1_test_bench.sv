`timescale 1ns/1ps


`include "ALU_1.sv"
//`include "ALU_synth.v"

module ALU_test_bench;

    logic [15:0] M;
    logic [15:0] N;
    logic [2:0] opcodes;
    logic carry_in;

    logic [15:0] W;
    logic zer;
    logic neg;
    logic ovf;
    logic grt;
    logic carry_out;

    ALU_1 simulation_ALU (
        .M(M),
        .N(N),
        .carry_in(carry_in),
        .opcodes(opcodes),
        .W(W),
        .zer(zer),
        .neg(neg),
        .ovf(ovf),
        .carry_out(carry_out),
        .grt(grt)
    );

    integer i;

    initial begin
        $display("Time | Opcode |      M |      N | Cin |      W | Z N G V Cout");
        $display("---------------------------------------------------------------");

        M = 16'h0000;
        N = 16'h0000;
        carry_in = 1'b0;
        opcodes = 3'b000;
        #10;

        $display("%4t |    %3b | %6d | %6d |   %1b | %6d | %1b %1b %1b %1b    %1b",
                 $time, opcodes, $signed(M), $signed(N), carry_in,
                 $signed(W), zer, neg, grt, ovf, carry_out);

        M = 16'hFFFD; N = 16'h0001; carry_in = 1'b0; opcodes = 3'b000;
        #10;
        $display("%4t |    %3b | %6d | %6d |   %1b | %6d | %1b %1b %1b %1b    %1b",
                 $time, opcodes, $signed(M), $signed(N), carry_in,
                 $signed(W), zer, neg, grt, ovf, carry_out);

        M = 16'h7FFF; N = 16'h0000; carry_in = 1'b1; opcodes = 3'b000;
        #10;
        $display("%4t |    %3b | %6d | %6d |   %1b | %6d | %1b %1b %1b %1b    %1b",
                 $time, opcodes, $signed(M), $signed(N), carry_in,
                 $signed(W), zer, neg, grt, ovf, carry_out);

        M = 16'h0000; N = 16'h8000; carry_in = 1'b0; opcodes = 3'b001;
        #10;
        $display("%4t |    %3b | %6d | %6d |   %1b | %6d | %1b %1b %1b %1b    %1b",
                 $time, opcodes, $signed(M), $signed(N), carry_in,
                 $signed(W), zer, neg, grt, ovf, carry_out);

        repeat (20) begin
            M = $random;
            N = $random;
            carry_in = $random;
            opcodes = $random;

            #10;
            $display("%4t |    %3b | %6d | %6d |   %1b | %6d | %1b %1b %1b %1b    %1b",
                     $time, opcodes, $signed(M), $signed(N), carry_in,
                     $signed(W), zer, neg, grt, ovf, carry_out);
        end

        $display("Simulation Finished at time %0t", $time);
        $finish;
    end

endmodule
