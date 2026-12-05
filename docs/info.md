<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

The `tt_um_chethana_counter` module is an 8-bit unsigned counter. On each rising
edge of `clk`, it increments by one unless the active-low `rst_n` input is low,
in which case it synchronously resets to zero. The 8-bit value naturally wraps
from 255 to 0. The count is available on `uo_out[7:0]`, with bit 0 on `uo[0]`
and bit 7 on `uo[7]`.

## How to test

Hold `rst_n` low through a rising clock edge and confirm the outputs are zero.
Release reset and check that `uo_out[7:0]` increments by one on each rising
edge, including the transition from `8'hff` to `8'h00`. Assert reset again
while the counter is nonzero and confirm it returns to zero on the next rising
edge. The UI and UIO inputs are unused; `uio_out` and `uio_oe` remain zero.

## External hardware

None

## Pin map

- `clk`: clock input
- `rst_n`: active-low synchronous reset
- `uo[0]`–`uo[7]`: count bits 0–7 (`uo[7:0]`)
- `ui[0]`–`ui[7]` and `uio[0]`–`uio[7]`: unused

## Pass condition

The hardware test passes when reset clears the count on a rising edge, each
subsequent rising edge increments it by one, the count wraps from 255 to 0, and
the bidirectional output pins remain disabled and low.
