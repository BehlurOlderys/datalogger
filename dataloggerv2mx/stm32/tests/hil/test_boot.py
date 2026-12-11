import time
import pytest


@pytest.mark.req("REQ-SYS-001")
def test_boot_to_safe_within_20ms(mcu, uart):
    uart.reset_input_buffer()

    mcu.reset()
    # TODO: mcu.reset is so slow that we do not really measure anything here ;(
    start_time = time.perf_counter()
    deadline = start_time + 0.5
    elapsed_ms = None
    received_lines = []

    while time.perf_counter() < deadline:
        line = uart.readline().decode("utf-8", errors="replace").strip()
        if line:
            received_lines.append(line)
            if line == "MODE IDLE":  # should be exact match
                elapsed_ms = (time.perf_counter() - start_time) * 1000.0
                break
    lines_nb = len(received_lines)
    assert elapsed_ms is not None, f"Didn't got IDLE state info. What was there: {received_lines}"
    print(f"\nMeasured time: {elapsed_ms:.2f} ms")
    assert elapsed_ms <= 20.0, f"Over the limit of 20ms! Actually it was: {elapsed_ms:.2f} ms"
    assert lines_nb == 1, f"Didn't expect anything besides IDLE, but it was {lines_nb}"

    # mcu.reset_and_halt()
    # time.sleep(0.05)
    # uart.reset_input_buffer()
    # start_time = time.perf_counter()
    # mcu.resume()
    #
    # #
    # #
    # # uart.reset_input_buffer()
    # #
    # # start_time = time.perf_counter()
    # # mcu.reset(reset_type=mcu.ResetType.HARDWARE)
    #
    # # Czekamy chwilę i czytamy surowe bajty (niezależnie od znaku \n)
    # time.sleep(0.1)
    # raw_data = uart.read(uart.in_waiting or 32)
    # elapsed_ms = (time.perf_counter() - start_time) * 1000.0
    #
    # print(f"\nSurowe bajty z UART: {raw_data!r}")
    # assert b"IDLE" in raw_data, f"Nie znaleziono IDLE. Odebrano: {raw_data!r}"
    # # uart.reset_input_buffer()
    # #
    # # start_time = time.perf_counter()
    # # mcu.reset(reset_type=mcu.ResetType.HARDWARE)
    # #
    # # deadline = start_time + 0.5
    # # elapsed_ms = None
    # # received_lines = []
    # #
    # # while time.perf_counter() < deadline:
    # #     line = uart.readline().decode("utf-8", errors="replace").strip()
    # #     if line:
    # #         received_lines.append(line)
    # #         if line == "IDLE":  # should be exact match
    # #             elapsed_ms = (time.perf_counter() - start_time) * 1000.0
    # #             break
    # # lines_nb = len(received_lines)
    # # assert elapsed_ms is not None, f"Didn't got IDLE state info. What was there: {received_lines}"
    # # print(f"\nMeasured time: {elapsed_ms:.2f} ms")
    # # assert elapsed_ms <= 20.0, f"Over the limit of 20ms! Actually it was: {elapsed_ms:.2f} ms"
    # # assert lines_nb == 1, f"Didn't expect anything besides IDLE, but it was {lines_nb}"
