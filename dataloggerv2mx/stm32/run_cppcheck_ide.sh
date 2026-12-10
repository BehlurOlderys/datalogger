#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

cd "${SCRIPT_DIR}/Debug" || exit 1

cppcheck --enable=all --addon=${SCRIPT_DIR}/../../misra.json --language=c --std=c99 --platform=unix32 \
  --checkers-report=${SCRIPT_DIR}/cppcheck.log \
  --suppress=missingIncludeSystem \
  --template="{file}:{line}:1: warning: [{id}] {message}" \
  -I ${SCRIPT_DIR}/Core/Inc \
  ${SCRIPT_DIR}/Core/Src
