#!/usr/bin/env python3
import argparse
from pathlib import Path
import yaml
from typing import List


def generate_sdd_from_code(code_files: List[str]):
    print(f"List of files: {code_files}")
    return [
        "nothing for now..."
    ]

def generate_forward_trace(req_yaml: str):
    return [
        "| REQ_FAKE_ID | whatever | SDD_MOD_001, SDD_FUNC_001 | nazwa_1, nazwa_2 |"
    ]

def generate_backward_trace(req_yaml: str):
    return [
        "| SDD_MOD_001 | nazwa_1 | REQ_FAKE_ID | --- |",
        "| SDD_FUNC_001 | nazwa_2 | REQ_FAKE_ID | --- |",
    ]

def generate_sdd(intro_file_path: str, arch_file_path: str, code_files: List[str], req_yaml_path: str, out_sdd_path: str) -> None:
    with open(intro_file_path) as intro:
        intro_lines = intro.readlines()
    with open(arch_file_path) as arch:
        arch_lines = arch.readlines()
    reqs = yaml.safe_load(Path(req_yaml_path).read_text(encoding="utf-8")) or []
    sdd_lines = [
        "# Software Design Document",
        "",
        "## 1. Introduction",
        *intro_lines,
        "## 2. Software Architectural Design",
        *arch_lines,
        "## 3. Software Detailed Design",
        *generate_sdd_from_code(code_files),
        "## Table A: Forward Traceability (SRS -> SDD)",
        "| Requirement ID | Short description | Design ID | Name in code |",
        "| :--- | :--- | :--- | :--- |",
        *generate_forward_trace(reqs),
        "",
        "## Table B: Backward Traceability (SDD -> SRS)",
        "| Design ID | Name in code | Related SRS ID | Justification (if no SRS ID) |",
        "| :--- | :--- | :--- | :--- |",
        *generate_backward_trace(reqs),
        ""
    ]

    out_path = Path(out_sdd_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(sdd_lines), encoding="utf-8")
    print(f"Generated {out_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate SDD.md from code and prewritten introduction and architecture paragraphs (in .md format)")
    parser.add_argument("--intro_md", "-i", required=True, help="Path to .md file with introduction paragraph")
    parser.add_argument("--arch_md", "-a", required=True, help="Path to .md file with architecture paragraph")
    parser.add_argument("--file_list", "-f", required=True, help="Path to files list (one file path per line format)")
    parser.add_argument("--req_yaml", "-r", required=True, help="Path to requirements.yaml")
    parser.add_argument("--output_md", "-o",  required=True, help="Output path for SRS.md")
    args = parser.parse_args()

    with open(args.file_list) as f:
        file_list = f.readlines()

    generate_sdd(intro_file_path=args.intro_md, arch_file_path=args.arch_md, code_files=file_list, req_yaml_path=args.req_yaml, out_sdd_path=args.output_md)
