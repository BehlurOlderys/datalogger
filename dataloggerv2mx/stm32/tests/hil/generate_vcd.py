import json
import yaml
from pathlib import Path

def generate_vcd(req_file="requirements.yaml", res_file="hil_test_results.json", out_file="vcd_report.md"):
    reqs = yaml.safe_load(Path(req_file).read_text(encoding="utf-8")) or []
    results_data = json.loads(Path(res_file).read_text(encoding="utf-8"))
    tests = results_data.get("tests", [])

    # Map requirement IDs -> list of test executions
    req_to_tests = {r["id"]: [] for r in reqs}
    known_req_ids = set(req_to_tests.keys())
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

    # Build ECSS Traceability Matrix
    lines = [
        "# ECSS Verification Control Document (VCD)",
        f"- **Execution Timestamp (UTC):** `{results_data.get('timestamp_utc', 'N/A')}`",
        f"- **Pytest Exit Status:** `{results_data.get('exit_status', 'N/A')}`\n",
        "## 1. Requirements Traceability & Compliance Matrix",
        "| Req ID | Level | Requirement Text | Method | Linked HIL Tests | ECSS Status |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |"
    ]

    untested_test_reqs = []

    for r in reqs:
        r_id = r["id"]
        level = r.get("level", "SRS").upper()
        method = r.get("verification_method", "N/A").upper()
        linked_tests = req_to_tests[r_id]

        if method != "TEST":
            status = f"N/A ({method})"
            test_names = "-"
        elif not linked_tests:
            status = "**NOT VERIFIED** (Missing Test)"
            test_names = "None"
            untested_test_reqs.append(r_id)
        else:
            outcomes = [t["outcome"] for t in linked_tests]
            test_names = "<br>".join(f"`{t['test_id']}` ({t['outcome']})" for t in linked_tests)
            if any(o == "failed" for o in outcomes):
                status = "**NON-COMPLIANT** (Failed)"
            elif all(o == "passed" for o in outcomes):
                status = "**COMPLIANT** (Passed)"
            else:
                status = "**PARTIAL / SKIPPED**"

        lines.append(f"| `{r_id}` | {level} | {r['text']} | {method} | {test_names} | {status} |")

    # Audit Checks (Bidirectional Traceability)
    lines.append("\n## 2. ECSS Audit Anomalies")
    lines.append(
        f"- **Untested `TEST` Requirements:** {', '.join(untested_test_reqs) if untested_test_reqs else 'None'}")
    lines.append(f"- **Orphaned / Invalid Test Links:** {', '.join(orphaned_tests) if orphaned_tests else 'None'}")

    Path(out_file).write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {out_file}")


if __name__ == "__main__":
    generate_vcd()