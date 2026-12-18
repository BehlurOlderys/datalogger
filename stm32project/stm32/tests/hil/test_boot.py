import time
import pytest

@pytest.mark.tc("IT-HIL-001")
@pytest.mark.req("REQ-SRS-001")
def test_reboot_to_idle_within_100ms(mcu, uart):
    time_limit_ms = 100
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
            if line == "MODE=IDLE":  # should be exact match
                elapsed_ms = (time.perf_counter() - start_time) * 1000.0

    lines_nb = len(received_lines)
    assert elapsed_ms is not None, f"Didn't got IDLE state info. What was there: {received_lines}"
    print(f"\nMeasured time: {elapsed_ms:.2f} ms")
    assert elapsed_ms <= time_limit_ms, f"Over the limit of {time_limit_ms}ms! Actually it was: {elapsed_ms:.2f}ms"
    assert lines_nb == 1, f"Didn't expect more lines besides MODE=IDLE, but it was {lines_nb}"
