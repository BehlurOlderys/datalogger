#!/usr/bin/env python3
import json
import argparse
from pathlib import Path
import csv


def parse_cppcheck_csv(csv_path: str) -> list[str]:
    rows = []
    with Path(csv_path).open(encoding="utf-8", newline="") as f:
        for row in csv.reader(f):
            if len(row) >= 5:
                file_path, line, severity, rule_id, msg = row[:5]
                # Strip workspace prefix if absolute path was passed
                if "dataloggerv2mx/" in file_path:
                    file_path = "dataloggerv2mx/" + file_path.split("dataloggerv2mx/", 1)[1]
                # Remove repetitive rule-texts license notice
                msg = msg.replace(" (use --rule-texts=<file> to get proper output)", "")
                rows.append((file_path, line, severity, rule_id, msg))

    if not rows:
        return ["**Result:** `PASS` — 0 Cppcheck / MISRA-C:2012 violations found."]

    lines_out = [
        f"**Summary:** {len(rows)} finding(s) reported by Cppcheck / MISRA-C:2012",
        "",
        "| File | Line | Severity | Rule / Check ID | Description |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for file_path, line, severity, rule_id, msg in rows:
        lines_out.append(f"| `{file_path}` | `{line}` | `{severity}` | `{rule_id}` | {msg} |")

    return lines_out

def parse_ceedling_json(ut_json_path: str) -> list[str]:
    data = json.loads(Path(ut_json_path).read_text(encoding="utf-8"))
    summary = data.get("Summary", {})
    lines_out = [
        f"**Summary:** {summary.get('passed', 0)}/{summary.get('total_tests', 0)} passed "
        f"({summary.get('failures', 0)} failed, {summary.get('ignored', 0)} ignored) "
        f"— Build duration: `{data.get('BuildDuration', 0.0):.3f}s`",
        "",
        "| Test File | Test Case | Verdict | Message |",
        "| :--- | :--- | :--- | :--- |",
    ]

    for t in data.get("PassedTests", []):
        lines_out.append(f"| `{t.get('file', '')}` | `{t.get('test', '')}` | **PASS** | Nominal |")
    for t in data.get("FailedTests", []):
        msg = t.get("message", "Failed").replace("\n", " ")
        lines_out.append(f"| `{t.get('file', '')}` | `{t.get('test', '')}` | **FAIL** | {msg} |")
    for t in data.get("IgnoredTests", []):
        msg = t.get("message", "Ignored").replace("\n", " ")
        lines_out.append(f"| `{t.get('file', '')}` | `{t.get('test', '')}` | **IGNORED** | {msg} |")

    return lines_out

def parse_gcovr_json(gcov_json_path: str) -> list[str]:
    data = json.loads(Path(gcov_json_path).read_text(encoding="utf-8"))
    lines_out = [
        "| Source File | Line Coverage | Branch Coverage | Condition (MC/DC) Coverage |",
        "| :--- | :--- | :--- | :--- |",
    ]

    tot_l, cov_l = 0, 0
    tot_b, cov_b = 0, 0
    tot_c, cov_c = 0, 0

    for f in data.get("files", []):
        fname = f.get("file", "unknown")
        file_lines = f.get("lines", [])

        fl_tot = len(file_lines)
        fl_cov = sum(1 for l in file_lines if l.get("count", 0) > 0)

        fb_tot = sum(len(l.get("branches", [])) for l in file_lines)
        fb_cov = sum(1 for l in file_lines for b in l.get("branches", []) if b.get("count", 0) > 0)

        fc_tot = sum(c.get("count", 0) for l in file_lines for c in l.get("conditions", []))
        fc_cov = sum(c.get("covered", 0) for l in file_lines for c in l.get("conditions", []))

        tot_l += fl_tot; cov_l += fl_cov
        tot_b += fb_tot; cov_b += fb_cov
        tot_c += fc_tot; cov_c += fc_cov

        l_str = f"{(fl_cov/fl_tot*100):.1f}% ({fl_cov}/{fl_tot})" if fl_tot else "N/A"
        b_str = f"{(fb_cov/fb_tot*100):.1f}% ({fb_cov}/{fb_tot})" if fb_tot else "N/A"
        c_str = f"{(fc_cov/fc_tot*100):.1f}% ({fc_cov}/{fc_tot})" if fc_tot else "N/A"

        lines_out.append(f"| `{fname}` | {l_str} | {b_str} | {c_str} |")

    tl_str = f"**{(cov_l/tot_l*100):.1f}%** ({cov_l}/{tot_l})" if tot_l else "N/A"
    tb_str = f"**{(cov_b/tot_b*100):.1f}%** ({cov_b}/{tot_b})" if tot_b else "N/A"
    tc_str = f"**{(cov_c/tot_c*100):.1f}%** ({cov_c}/{tot_c})" if tot_c else "N/A"
    lines_out.append(f"| **TOTAL** | {tl_str} | {tb_str} | {tc_str} |")

    return lines_out

def generate_svr(hil_json_path: str, gcov_json_path:str, unit_json_path:str, misra_csv_path:str, output_md_path: str) -> None:
    data = json.loads(Path(hil_json_path).read_text(encoding="utf-8"))
    cfg = data.get("configuration", {})
    tests = data.get("tests", [])

    total = len(tests)
    passed = sum(1 for t in tests if t.get("outcome") == "passed")
    failed = total - passed
    overall_verdict = "PASS" if data.get("exit_status") == 0 and failed == 0 else "FAIL"

    lines = [
        "# Software Verification Report (SVR)",
        "",
        f"**Overall Verification Verdict:** `{overall_verdict}` ({passed}/{total} HIL tests passed)",
        "",
        "## 1. Verification Baseline & Environment",
        "",
        "| Parameter | Value |",
        "| :--- | :--- |",
        f"| **Execution Timestamp (UTC)** | `{data.get('timestamp_utc', 'N/A')}` |",
        f"| **Target MCU** | `{cfg.get('target_mcu', 'N/A')}` |",
        f"| **MCU Silicon UID** | `{cfg.get('stm32_silicon_uid', 'N/A')}` |",
        f"| **Firmware Binary SHA-256** | `{cfg.get('firmware_binary_sha256', 'N/A')}` |",
        f"| **Test Repository Git SHA** | `{cfg.get('test_repo_git_sha', 'N/A')}` |",
        f"| **Debug Probe UID** | `{cfg.get('debug_probe_uid', 'N/A')}` |",
        f"| **Host Environment** | `{cfg.get('host_os', 'N/A')}` / Python `{cfg.get('python_version', 'N/A')}` |",
        "",
        "## 2. Static Code Analysis (Cppcheck / MISRA-C)",
        "",
        *parse_cppcheck_csv(misra_csv_path),
        "",
        "## 3. Software Unit Test Results & Coverage",
        "",
        "### Unit Test Execution",
        "",
        *parse_ceedling_json(unit_json_path),
        "",
        "### Code Coverage Summary",
        "",
        *parse_gcovr_json(gcov_json_path),
        "",
        "## 4. Hardware-Software Integration Test Results (HIL)",
        "",
        "| Test ID | Requirement(s) | Duration (s) | Verdict | Notes / Failure Reason |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]

    for t in tests:
        test_id = t.get("test_id", "UNKNOWN")
        reqs = ", ".join(f"`{r}`" for r in t.get("requirements", [])) or "-"
        duration = f"{t.get('duration_s', 0.0):.3f}"
        outcome = t.get("outcome", "unknown").upper()
        verdict_badge = f"**{outcome}**"
        notes = t.get("details") or t.get("failure_reason") or "Nominal"

        lines.append(f"| `{test_id}` | {reqs} | {duration} | {verdict_badge} | {notes} |")

    lines.append("")

    out_path = Path(output_md_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {out_path} ({passed}/{total} passed)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate SVR.md from test results.")
    parser.add_argument("--hil_json", "-i", required=True, help="Path to input HIL JSON file")
    parser.add_argument("--gcov_json", "-g", required=True, help="Path to input GCOV results JSON file")
    parser.add_argument("--unit_json", "-u", required=True, help="Path to input UT results JSON file")
    parser.add_argument("--misra_csv", "-m", required=True, help="Path to input MISRA results CSV file")
    parser.add_argument("--output_md", "-o", required=True, help="Path to output SVR Markdown file")
    args = parser.parse_args()

    generate_svr(
        hil_json_path=args.hil_json,
        gcov_json_path=args.gcov_json,
        unit_json_path=args.unit_json,
        misra_csv_path=args.misra_csv,
        output_md_path=args.output_md)
