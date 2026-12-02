#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""short-drama-factory v6.0 统一自检入口（覆盖全套 6 个引擎自检，纯骨架无样章版）

用法:
    python scripts/run_all_checks.py
"""
import os
import subprocess
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = [
    "validate_episode.py",
    "validate_series.py",
    "rolling_checkpoint.py",
    "final_qc.py",
    "extract_world_rules.py",
    "export_script_json.py",
]


def main():
    failed = []
    for name in SCRIPTS:
        path = os.path.join(SCRIPT_DIR, name)
        if not os.path.isfile(path):
            print(f"[-] 缺失脚本: {name}")
            failed.append(name)
            continue
        res = subprocess.run([sys.executable, path, "--self-test"], capture_output=True, text=True)
        sys.stdout.write(res.stdout)
        if res.stderr:
            sys.stderr.write(res.stderr)
        if res.returncode != 0:
            failed.append(name)

    if failed:
        print(f"[-] 自检未全部通过: {failed}")
        return 1
    print(f"[+] 全部 {len(SCRIPTS)} 项引擎自检 PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
