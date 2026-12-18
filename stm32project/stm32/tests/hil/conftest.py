import pytest
import serial
import json
import hashlib
import time
from pathlib import Path
import platform
import subprocess
from pyocd.core.helpers import ConnectHelper
from datetime import datetime, timezone

SERIAL_PORT = "/dev/ttyACM0"
BAUD_RATE = 921600
TARGET_MCU = "stm32c031k4ux"
STM32C0_UID_ADDR = 0x1FFF7550
STM32_ROOT = Path(__file__).resolve().parent.parent.parent
FW_BINARY_PATH = STM32_ROOT / "Debug" / "dataloggerv2.elf"


def _sha256_file(filepath: Path) -> str:
    if not filepath.exists():
        return f"FILE_NOT_FOUND ({filepath})"
    return hashlib.sha256(filepath.read_bytes()).hexdigest()[:16]

def _get_git_sha() -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        return "UNKNOWN"

@pytest.fixture
def start_from_idle_state(uart):
    uart.write(b"I")
    start_time = time.perf_counter()
    deadline = start_time + 0.5
    success = False

    while time.perf_counter() < deadline:
        line = uart.readline().decode("utf-8", errors="replace").strip()
        if line and line == "MODE=IDLE":
            success = True
            break

    assert success == True

    yield


@pytest.fixture(scope="session")
def mcu(request):
    session = ConnectHelper.session_with_chosen_probe(target_override=TARGET_MCU)
    session.open()
    target = session.board.target
    # Read 96-bit silicon UID directly from STM32C031
    uid_words = [target.read32(STM32C0_UID_ADDR + offset) for offset in (0, 4, 8)]
    stm32_uid = "".join(f"{w:08X}" for w in uid_words)

    request.config._ecss_metadata = {
        "target_mcu": TARGET_MCU,
        "stm32_silicon_uid": stm32_uid,
        "debug_probe_uid": session.probe.unique_id,
        "firmware_binary_sha256": _sha256_file(FW_BINARY_PATH),
        "test_repo_git_sha": _get_git_sha(),
        "host_os": f"{platform.system()} {platform.release()}",
        "python_version": platform.python_version(),
    }

    yield target
    session.close()

@pytest.fixture
def uart():
    ser = serial.Serial(SERIAL_PORT, baudrate=BAUD_RATE, timeout=1.0)
    time.sleep(0.2)
    yield ser
    ser.close()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # Only record the actual test execution phase (ignore setup/teardown unless they fail)
    if report.when == "call" or (report.when in ("setup", "teardown") and report.failed):
        req_markers = [mark.args[0] for mark in item.iter_markers(name="req")]
        tc_markers = [mark.args[0] for mark in item.iter_markers(name="tc")]

        if not hasattr(item.config, "_ecss_results"):
            item.config._ecss_results = []

        item.config._ecss_results.append({
            "test_id": tc_markers[0] if tc_markers else item.nodeid,
            "requirements": req_markers,
            "outcome": report.outcome,  # 'passed', 'failed', 'skipped'
            "duration_s": round(report.duration, 4),
            "failure_reason": str(report.longrepr) if report.failed else None
        })


def pytest_sessionfinish(session, exitstatus):
    results = getattr(session.config, "_ecss_results", [])
    metadata = getattr(session.config, "_ecss_metadata", {})

    report_data = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "exit_status": exitstatus,
        "configuration": metadata,
        "tests": results
    }
    with open("hil_test_results.json", "w", encoding="utf-8") as f:
        json.dump(report_data, f, indent=2)