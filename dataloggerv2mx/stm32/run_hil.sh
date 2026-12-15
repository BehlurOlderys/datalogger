#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR=".venv"
cd "${SCRIPT_DIR}" || exit 1

if [ ! -d "$VENV_DIR" ]; then
    echo "Error: Directory '$TARGET_DIR' not found. You should probably create virtual environment to run HIL tests"
    exit 1
fi
ACTIVATE_FILEPATH="${VENV_DIR}/bin/activate"
if [ ! -f "$ACTIVATE_FILEPATH" ]; then
    echo "Error: File '$ACTIVATE_FILEPATH' not found."
    exit 1
fi
source .venv/bin/activate
pytest tests/hil -v -s