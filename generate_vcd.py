#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path
import yaml


def scan_unity_tests(test_dir: str, ut_json_path: str) -> dict[str, list[dict]]:
    ut_data = json.loads(Path(ut_json_path).read_text(encoding="utf-8"))
    passed_funcs = {t["test"] for t in ut_data.get("PassedTests", [])}
    failed_funcs = {t["test"] for t in ut_data.get("FailedTests", [])}

    pattern = re.compile(r"/\*\*(.*?)\*/\s*void\s+(test_\w+)\s*\(", re.DOTALL)
    req_map: dict[str, list[dict]] = {}

    for c_file in Path(test_dir).rglob("test_*.c"):
        content = c_file.read_text(encoding="utf-8")
        for comment, func_name in pattern.findall(content):
            tc_match = re.search(r"@tc\s+([\w-]+)", comment)
            req_matches = re.findall(r"@req\s+([\w-]+)", comment)
            tc_id = tc_match.group(1) if tc_match else func_name

            if func_name in passed_funcs:
                status = "PASS"
            elif func_name in failed_funcs:
                status = "FAIL"
            else:
                status = "NOT RUN"

            for req_id in req_matches:
                req_map.setdefault(req_id, []).append({
                    "tc_id": tc_id,
                    "level": "UT",
                    "status": status,
                })

    return req_map


def scan_hil_tests(hil_json_path: str) -> dict[str, list[dict]]:
    hil_data = json.loads(Path(hil_json_path).read_text(encoding="utf-8"))
    req_map: dict[str, list[dict]] = {}

    for t in hil_data.get("tests", []):
        tc_id = t.get("test_id", "UNKNOWN")
        status = "PASS" if t.get("outcome") == "passed" else "FAIL"
        for req_id in t.get("requirements", []):
            req_map.setdefault(req_id, []).append({
                "tc_id": tc_id,
                "level": "IT (HIL)",
                "status": status,
            })

    return req_map


def generate_vcd(
    req_yaml_path: str,
    unity_test_dir: str,
    ut_json_path: str,
    hil_json_path: str,
    out_vcd_path: str,
) -> None:
    reqs = yaml.safe_load(Path(req_yaml_path).read_text(encoding="utf-8")) or []
    ut_map = scan_unity_tests(unity_test_dir, ut_json_path)
    hil_map = scan_hil_tests(hil_json_path)

    vcd_lines = [
        "# Verification Control Document (VCD)",
        "",
        "| Requirement ID | Method | Linked Test Case(s) | Close-Out Artifact | Status |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]

    for r in reqs:
        req_id = r["id"]
        linked = ut_map.get(req_id, []) + hil_map.get(req_id, [])

        if not linked:
            tc_str = "_None_"
            status = "**OPEN** (No tests linked)"
        else:
            tc_str = ", ".join(f"`{item['tc_id']}` ({item['level']}: {item['status']})" for item in linked)
            all_passed = all(item["status"] == "PASS" for item in linked)
            status = "**VERIFIED**" if all_passed else "**FAILED / INCOMPLETE**"

        vcd_lines.append(
            f"| `{req_id}` | `{r.get('verification_method', 'TEST')}` | {tc_str} | `SVR.md` | {status} |"
        )

    vcd_lines.append("")

    out_path = Path(out_vcd_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(vcd_lines), encoding="utf-8")
    print(f"Generated {out_path} ({len(reqs)} requirements traced)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate VCD.md from requirements.yaml and test results.")
    parser.add_argument("--req_yaml", "-r", required=True, help="Path to requirements.yaml")
    parser.add_argument("--unity_dir", "-c", required=True, help="Directory containing Unity test_*.c files")
    parser.add_argument("--unit_json", "-u", required=True, help="Path to Ceedling report.json")
    parser.add_argument("--hil_json", "-i", required=True, help="Path to hil_results.json")
    parser.add_argument("--output_md", "-o", required=True, help="Output path for SVCD.md")
    args = parser.parse_args()

    generate_vcd(
        args.req_yaml,
        args.unity_dir,
        args.unit_json,
        args.hil_json,
        args.output_md,
    )
