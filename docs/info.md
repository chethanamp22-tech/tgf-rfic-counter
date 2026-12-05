<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

An 8-bit counter that increments every clock and resets to 0 when rst_n is low.

## How to test

Hold rst_n low for a few clocks, release it, apply a clock, and the outputs uo_out[7:0] count up in binary.

## External hardware

None

## Pin map
Clk is the clock, rst_n is the reset, uo_out[7:0] is the count, and the rest are unused.

## Pass condition

The count increments by 1 each rising edge and wraps from 255 to 0.
