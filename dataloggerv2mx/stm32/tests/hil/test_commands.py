import time
import pytest


def simple_command_reply(uart, command_bin, expected_string, time_limit_ms):
    uart.reset_input_buffer()
    uart.write(command_bin)
    start_time = time.perf_counter()
    deadline = start_time + 0.5
    received_lines = []

    elapsed_ms = -1
    while time.perf_counter() < deadline:
        line = uart.readline().decode("utf-8", errors="replace").strip()
        if line:
            received_lines.append(line)
            if line == expected_string:
                elapsed_ms = (time.perf_counter() - start_time) * 1000.0

    print(f"\nReceived: {received_lines} in {elapsed_ms:.2f} ms")
    nb_lines = len(received_lines)
    assert nb_lines <= 2, f"Maximum 2 lines expected, but had {nb_lines}"
    assert expected_string in received_lines, f"Couldn't find <<{expected_string}>> in responses"
    assert elapsed_ms <= time_limit_ms, f"Expected time limit of {time_limit_ms}ms exceeded: {elapsed_ms:.2f} ms "

# @pytest.mark.req("REQ-TC-001")
# def test_command_I_returns_idle_mode(uart):
#     simple_command_reply(uart, b"I", "MODE=IDLE", 50)
#
# @pytest.mark.req("REQ-TC-002")
# def test_command_T_returns_uart_txt_mode(uart, start_from_idle_state):
#     simple_command_reply(uart, b"T", "MODE=UART_TXT", 100)
#
# @pytest.mark.req("REQ-TC-003")
# def test_command_B_returns_uart_bin_mode(uart, start_from_idle_state):
#     simple_command_reply(uart, b"B", "MODE=UART_BIN", 100)
#
# @pytest.mark.req("REQ-TC-004")
# def test_command_L_sets_slow_measurement(uart, start_from_idle_state):
#     simple_command_reply(uart, b"L", "MEAS=48", 100)
#
# @pytest.mark.req("REQ-TC-005")
# def test_command_D_sets_debug_measurement(uart, start_from_idle_state):
#     simple_command_reply(uart, b"D", "MEAS=12", 100)
#
# @pytest.mark.req("REQ-TC-006")
# def test_command_O_turns_off_measurement(uart, start_from_idle_state):
#     simple_command_reply(uart, b"O", "MEAS=03", 100)
