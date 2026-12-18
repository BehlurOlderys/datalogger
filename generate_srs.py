#!/usr/bin/env python3
import argparse
from pathlib import Path
import yaml


def generate_srs(req_yaml_path: str, out_srs_path: str) -> None:
    reqs = yaml.safe_load(Path(req_yaml_path).read_text(encoding="utf-8")) or []

    srs_lines = [
        "# Software Requirements Specification (SRS)",
        "",
        "| Requirement ID | Level | Requirement Statement | Method |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for r in reqs:
        srs_lines.append(
            f"| `{r['id']}` | {r.get('level', 'SRS')} | {r['text']} | `{r.get('verification_method', 'TEST')}` |"
        )
    srs_lines.append("")

    out_path = Path(out_srs_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(srs_lines), encoding="utf-8")
    print(f"Generated {out_path} ({len(reqs)} requirements)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate SRS.md from requirements.yaml.")
    parser.add_argument("--req_yaml", "-r", required=True, help="Path to requirements.yaml")
    parser.add_argument("--output_md", "-o",  required=True, help="Output path for SRS.md")
    args = parser.parse_args()

    generate_srs(args.req_yaml, args.output_md)
