import pytest
import serial
import time
from pyocd.core.helpers import ConnectHelper

SERIAL_PORT = "/dev/ttyACM0"
BAUD_RATE = 921600
TARGET_MCU = "stm32c031k4ux"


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
