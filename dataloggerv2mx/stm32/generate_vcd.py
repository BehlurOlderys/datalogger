import json
from pathlib import Path
import yaml

# Resolve paths relative to this script so it works from any working directory
SCRIPT_DIR = Path(__file__).resolve().parent

def generate_vcd(
    req_file: Path = SCRIPT_DIR / "requirements.yaml",
    res_file: Path = SCRIPT_DIR / "hil_test_results.json",
    out_file: Path = SCRIPT_DIR / "vcd_report.md",
):
    reqs = yaml.safe_load(req_file.read_text(encoding="utf-8")) or []
    results_data = json.loads(res_file.read_text(encoding="utf-8"))
    tests = results_data.get("tests", [])
    cfg = results_data.get("configuration", {})

    # Map requirement IDs -> list of test executions
    req_to_tests = {r["id"]: [] for r in reqs}
    orphaned_tests = []

    for t in tests:
        linked = t.get("requirements", [])
        if not linked:
            orphaned_tests.append(t["test_id"])
        for r_id in linked:
            if r_id in req_to_tests:
                req_to_tests[r_id].append(t)
            else:
                orphaned_tests.append(f"{t['test_id']} (unknown ID: {r_id})")

    lines = [
        "# ECSS Verification Control Document (VCD)",
        f"- **Execution Timestamp (UTC):** `{results_data.get('timestamp_utc', 'N/A')}`",
        f"- **Pytest Exit Status:** `{results_data.get('exit_status', 'N/A')}`\n",
        "## 1. Test Configuration & Environment",
        "| Parameter | Value |",
        "| :--- | :--- |",
        f"| **Target MCU** | `{cfg.get('target_mcu', 'N/A')}` |",
        f"| **STM32 Silicon UID** | `{cfg.get('stm32_silicon_uid', 'N/A')}` |",
        f"| **Debug Probe UID** | `{cfg.get('debug_probe_uid', 'N/A')}` |",
        f"| **Firmware Binary SHA-256** | `{cfg.get('firmware_binary_sha256', 'N/A')}` |",
        f"| **Test Repo Git SHA** | `{cfg.get('test_repo_git_sha', 'N/A')}` |",
        f"| **Host OS / Python** | `{cfg.get('host_os', 'N/A')}` (Python `{cfg.get('python_version', 'N/A')}`) |\n",
        "## 2. Requirements Traceability & Compliance Matrix",
        "| Req ID | Level | Requirement Text | Method | Linked HIL Tests | Status |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]

    untested_test_reqs = []
    test_reqs = [r for r in reqs if r.get("verification_method", "").upper() == "TEST"]
    total_test_reqs = len(test_reqs)
    passed_reqs = 0

    for r in reqs:
        r_id = r["id"]
        level = r.get("level", "SRS").upper()
        method = r.get("verification_method", "N/A").upper()
        linked_tests = req_to_tests[r_id]

        # Prevent Req ID from ever wrapping across lines
        req_id_cell = f'<span style="white-space: nowrap;"><code>{r_id}</code></span>'

        if method != "TEST":
            status = f'<span style="color: #656d76;">N/A ({method})</span>'
            test_names = "-"
        elif not linked_tests:
            status = '<span style="color: #cf222e; font-weight: bold;">NOT VERIFIED (Missing Test)</span>'
            test_names = "None"
            untested_test_reqs.append(r_id)
        else:
            outcomes = [t["outcome"] for t in linked_tests]
            test_names = "<br>".join(f"`{t['test_id']}` ({t['outcome']})" for t in linked_tests)
            if any(o == "failed" for o in outcomes):
                status = '<span style="color: #cf222e; font-weight: bold;">NON-COMPLIANT (Failed)</span>'
            elif all(o == "passed" for o in outcomes):
                passed_reqs += 1
                status = '<span style="color: #1a7f37; font-weight: bold;">COMPLIANT (Passed)</span>'
            else:
                status = '<span style="color: #9a6700; font-weight: bold;">PARTIAL / SKIPPED</span>'

        lines.append(f"| {req_id_cell} | {level} | {r['text']} | {method} | {test_names} | {status} |")

    lines.append("\n## 3. ECSS Audit Anomalies")
    lines.append(f"- **Untested `TEST` Requirements:** {', '.join(untested_test_reqs) if untested_test_reqs else 'None'}")
    lines.append(f"- **Orphaned / Invalid Test Links:** {', '.join(orphaned_tests) if orphaned_tests else 'None'}")

    out_file.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {out_file}")
    all_ok = (passed_reqs == total_test_reqs) and (len(orphaned_tests) == 0) and (total_test_reqs > 0)
    badge_data = {
        "schemaVersion": 1,
        "label": "HIL Verification",
        "message": f"{passed_reqs}/{total_test_reqs} passed",
        "color": "brightgreen" if all_ok else "red",
    }
    badge_file = out_file.parent / "badge.json"
    badge_file.write_text(json.dumps(badge_data, indent=2), encoding="utf-8")
    print(f"Generated {badge_file}")


if __name__ == "__main__":
    generate_vcd()