#!/bin/bash
python3 generate_svr.py -i dataloggerv2mx/stm32/hil_test_results.json -g dataloggerv2mx/stm32/tests/unit/build/artifacts/gcov/gcovr/GcovCoverage.json -u dataloggerv2mx/stm32/tests/unit/build/artifacts/gcov/tests_report.json -m raport_misra.csv -o docs/SVR.md
python3 generate_srs.py -r dataloggerv2mx/stm32/requirements.yaml -o docs/SRS.md
python3 generate_vcd.py -r dataloggerv2mx/stm32/requirements.yaml -c dataloggerv2mx/stm32/tests/unit/test/ -u dataloggerv2mx/stm32/tests/unit/build/artifacts/gcov/tests_report.json -i dataloggerv2mx/stm32/hil_test_results.json -o docs/VCD.md

