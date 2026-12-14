"""Run the public tests in separate Python processes."""

import argparse
from pathlib import Path
import subprocess
import sys

TASKS = Path(__file__).resolve().parent / "tasks"
IDS = ("P1", "P2", "P3", "R1", "R2", "R3")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", nargs="?", choices=IDS, type=str.upper,
                        help="Task ID (default: all tasks)")
    selected = parser.parse_args().task
    tasks = (selected,) if selected else IDS
    failed = []
    for task in tasks:
        print(f"\n=== {task} ===", flush=True)
        result = subprocess.run(
            [sys.executable, "-B", "test_public.py"], cwd=TASKS / task,
            stderr=subprocess.STDOUT,
        )
        if result.returncode:
            failed.append(task)

    print(f"\nPublic tests passed: {len(tasks) - len(failed)}/{len(tasks)} tasks")
    if failed:
        print("Failed:", ", ".join(failed))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
