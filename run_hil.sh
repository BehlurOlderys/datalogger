#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TESTS_DIR="${SCRIPT_DIR}/stm32project/stm32/tests/hil"
VENV_DIR="${TESTS_DIR}/.venv"
cd "${TESTS_DIR}" || exit 1

if [ ! -d "$VENV_DIR" ]; then
    echo "Error: Directory '$VENV_DIR' not found. You should probably create virtual environment to run HIL tests"
    exit 1
fi
ACTIVATE_FILEPATH="${VENV_DIR}/bin/activate"
if [ ! -f "$ACTIVATE_FILEPATH" ]; then
    echo "Error: File '$ACTIVATE_FILEPATH' not found."
    exit 1
fi
source .venv/bin/activate
pytest . -v -s
POTENTIAL_OUTPUT_PATH="${TESTS_DIR}/hil_test_results.json"

if [ ! -f "$POTENTIAL_OUTPUT_PATH" ]; then
    echo "Error: File '$POTENTIAL_OUTPUT_PATH' not found."
    exit 1
fi
cp "${POTENTIAL_OUTPUT_PATH}" "${SCRIPT_DIR}/"