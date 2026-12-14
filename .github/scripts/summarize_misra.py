import os
import sys
from collections import Counter, defaultdict

csv_file = sys.argv[1]

GREEN_MISRA_FAILS_THRESHOLD=10
YELLOW_MISRA_FAILS_THRESHOLD=20

misra_counts = Counter()
cppcheck_counts = Counter()
file_violations = defaultdict(list)

IGNORE_IDS = {
    "missingIncludeSystem",
    "missingInclude",
    "normalCheckLevelMaxBranches",
    "toomanyconfigs",
    "misra-config",
}

with open(csv_file, "r", encoding="utf-8", errors="replace") as f:
    for raw_line in f:
        line = raw_line.strip()
        if not line:
            continue
        parts = line.split(",", 4)
        if len(parts) < 5:
            continue

        filepath, line_no, severity, rule_id, message = parts
        if rule_id in IGNORE_IDS:
            continue

        # Convert absolute runner path to repo-relative path (needed for GitHub annotations)
        workspace = os.environ.get("GITHUB_WORKSPACE", "")
        if workspace and filepath.startswith(workspace):
            repo_path = os.path.relpath(filepath, workspace)
        elif "/dataloggerv2mx/" in filepath:
            repo_path = "dataloggerv2mx/" + filepath.split("/dataloggerv2mx/", 1)[1]
        else:
            repo_path = filepath

        if rule_id.startswith("misra-c2012-"):
            rule_num = rule_id.replace("misra-c2012-", "")
            misra_counts[rule_num] += 1
            display_rule = f"MISRA C:2012 Rule {rule_num}"
            display_msg = "<redacted>"  # Keep proprietary MISRA text out of public logs
        else:
            cppcheck_counts[rule_id] += 1
            display_rule = rule_id
            display_msg = message

        file_violations[repo_path].append((int(line_no), severity, display_rule, display_msg))

        # Emit GitHub Actions inline annotation (shows on PR diffs & run summary)
        ann_msg = display_rule if display_msg == "-" else f"{display_rule}: {display_msg}"
        print(f"::warning file={repo_path},line={line_no}::{ann_msg}")

total_misra = sum(misra_counts.values())
total_cppcheck = sum(cppcheck_counts.values())
total_all = total_misra + total_cppcheck

# Build Markdown Summary
lines = [
    "## 🛡️ Static Analysis Report (Cppcheck & MISRA C:2012)",
    f"- **MISRA C:2012 Violations:** `{total_misra}`",
    f"- **Cppcheck Findings:** `{total_cppcheck}`",
    f"- **Files with Findings:** `{len(file_violations)}`\n",
]

if misra_counts:
    lines.append("### 📋 MISRA C:2012 Violated Rules")
    lines.append("| Rule | Count |")
    lines.append("| :--- | :---: |")
    for rule, count in sorted(misra_counts.items(), key=lambda x: (-x[1], x[0])):
        lines.append(f"| `MISRA C:2012 Rule {rule}` | **{count}** |")
    lines.append("")

if cppcheck_counts:
    lines.append("### 🔍 Cppcheck Issues")
    lines.append("| Check ID | Count |")
    lines.append("| :--- | :---: |")
    for check_id, count in sorted(cppcheck_counts.items(), key=lambda x: (-x[1], x[0])):
        lines.append(f"| `{check_id}` | **{count}** |")
    lines.append("")

if file_violations:
    lines.append("### 📍 Detailed Line-by-Line Violations")
    for repo_path in sorted(file_violations.keys()):
        items = sorted(file_violations[repo_path], key=lambda x: x[0])
        lines.append(f"<details><summary><code>{repo_path}</code> ({len(items)} findings)</summary>\n")
        lines.append("| Line | Severity | Rule / Check ID | Details |")
        lines.append("| :---: | :---: | :--- | :--- |")
        for line_no, severity, display_rule, display_msg in items:
            safe_msg = display_msg.replace("|", "\\|")
            lines.append(f"| `{line_no}` | {severity} | `{display_rule}` | {safe_msg} |")
        lines.append("\n</details>\n")
else:
    lines.append("✅ **Zero violations found!**\n")

summary_md = "\n".join(lines)

summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
if summary_path:
    with open(summary_path, "a", encoding="utf-8") as f:
        f.write(summary_md + "\n")

# Export badge values for Step 3
badge_msg = f"{total_misra} violations" if total_misra > 0 else "0 violations"
badge_color = "brightgreen" if total_misra < GREEN_MISRA_FAILS_THRESHOLD else ("yellow" if total_misra < YELLOW_MISRA_FAILS_THRESHOLD else "red")

env_path = os.environ.get("GITHUB_ENV")
if env_path:
    with open(env_path, "a", encoding="utf-8") as f:
        f.write(f"BADGE_MESSAGE={badge_msg}\n")
        f.write(f"BADGE_COLOR={badge_color}\n")
