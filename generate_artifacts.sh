#!/bin/bash
 python3 generate_srs.py \
  --req_yaml requirements.yaml \
  --output_md docs/SRS.md

python3 generate_sdd.py \
  --intro_md docs/SDD_intro.md \
  --arch_md docs/SDD_architecture.md \
  --file_list files_list_for_sdd.txt \
  --req_yaml requirements.yaml \
  --output_md docs/SDD.md

python3 generate_vcd.py \
  --req_yaml requirements.yaml \
  --unity_dir stm32project/stm32/tests/unit/test \
  --unit_json stm32project/stm32/tests/unit/build/artifacts/gcov/tests_report.json \
  --hil_json hil_test_results.json \
  --output_md docs/SVCD.md

python3 generate_svr.py \
  --hil_json hil_test_results.json \
  --gcov_json stm32project/stm32/tests/unit/build/artifacts/gcov/gcovr/GcovCoverage.json \
  --unit_json stm32project/stm32/tests/unit/build/artifacts/gcov/tests_report.json \
  --misra_csv raport_misra.csv \
  --output_md docs/SVR.md