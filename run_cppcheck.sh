#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CORE_DIR="${SCRIPT_DIR}/stm32project/stm32/Core"
echo "Core dir = ${CORE_DIR}"
cppcheck -v --enable=all --addon=misra --language=c --std=c99 --platform=arm32-wchar_t4 -D__GNUC__\
            --checkers-report="${SCRIPT_DIR}/cppcheck.log" \
            --suppress=missingIncludeSystem \
            --template="{file},{line},{severity},{id},{message}" \
            -i "${CORE_DIR}/Src/sysmem.c" \
            -i "${CORE_DIR}/Src/syscalls.c" \
            -i "${CORE_DIR}/Src/stm32c0xx_it.c" \
            -i "${CORE_DIR}/Src/system_stm32c0xx.c" \
            -I "${CORE_DIR}/Inc" \
            -I "${CORE_DIR}/Src" \
            "${CORE_DIR}/Src" 2> raport_misra.csv