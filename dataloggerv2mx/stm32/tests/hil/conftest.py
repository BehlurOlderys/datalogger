import pytest
import serial
import time
from pyocd.core.helpers import ConnectHelper

SERIAL_PORT = "/dev/ttyACM0"
BAUD_RATE = 921600
TARGET_MCU = "stm32c031k4ux"

@pytest.fixture
def start_from_idle_state(uart):
    uart.write(b"I")
    start_time = time.perf_counter()
    deadline = start_time + 0.5
    received_lines = []
    success = False

    while time.perf_counter() < deadline:
        line = uart.readline().decode("utf-8", errors="replace").strip()
        if line and line == "MODE=IDLE":
            success = True
            break

    assert success == True

    yield


@pytest.fixture(scope="session")
def mcu():
    session = ConnectHelper.session_with_chosen_probe(target_override=TARGET_MCU)
    session.open()
    yield session.board.target
    session.close()


@pytest.fixture
def uart():
    ser = serial.Serial(SERIAL_PORT, baudrate=BAUD_RATE, timeout=1.0)
    time.sleep(0.2)
    yield ser
    ser.close()
