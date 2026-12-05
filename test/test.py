# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, RisingEdge, Timer


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")

    # Set the clock period to 10 us (100 KHz)
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    dut.ena.value = 1
    dut.ui_in.value = 0xA5
    dut.uio_in.value = 0x5A
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)
    await Timer(1, unit="ns")
    assert int(dut.uo_out.value) == 0

    dut.rst_n.value = 1

    for expected in range(1, 257):
        await RisingEdge(dut.clk)
        await Timer(1, unit="ns")
        assert int(dut.uo_out.value) == (expected & 0xFF)

    for expected in range(1, 14):
        await RisingEdge(dut.clk)
        await Timer(1, unit="ns")
        assert int(dut.uo_out.value) == expected

    dut.rst_n.value = 0
    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")
    assert int(dut.uo_out.value) == 0

    dut.rst_n.value = 1
    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")
    assert int(dut.uo_out.value) == 1
    assert int(dut.uio_out.value) == 0
    assert int(dut.uio_oe.value) == 0
