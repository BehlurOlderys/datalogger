import time
import pytest


@pytest.mark.req("REQ-TC-001")
def test_command_I_returns_idle_mode(uart):
    uart.reset_input_buffer()

    uart.write(b"I")
    start_time = time.perf_counter()
    deadline = start_time + 0.5
    received_lines = []

    while time.perf_counter() < deadline:
        line = uart.readline().decode("utf-8", errors="replace").strip()
        if line:
            received_lines.append(line)
            if line == "MODE=IDLE":
                elapsed_ms = (time.perf_counter() - start_time) * 1000.0

    print(f"\nReceived: {received_lines} w czasie {elapsed_ms:.2f} ms")
    nb_lines = len(received_lines)
    assert nb_lines <= 2, f"Maximum 2 lines expected, but had {nb_lines}"
    assert "MODE=IDLE" in received_lines, f"Couldn't find <<MODE=IDLE>> in responses"
    assert elapsed_ms <= 10.0, f"Expected time limit of 10ms exceeded: {elapsed_ms:.2f} ms "
