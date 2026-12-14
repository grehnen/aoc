import argparse
import subprocess
import sys

from aoc_utils.harness import NO_EXAMPLES_FLAG
from aoc_utils.target import add_target_args, resolve_target


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="run-day",
        description="Run <year>/d<day>.py, or the last modified solution if no day is given.",
    )
    add_target_args(parser)
    parser.add_argument(
        NO_EXAMPLES_FLAG, action="store_true", help="skip example inputs"
    )
    args = parser.parse_args()
    target = resolve_target(parser, args)

    print(f"Running {target}", flush=True)
    extra = [NO_EXAMPLES_FLAG] if args.no_examples else []
    try:
        result = subprocess.run([sys.executable, target, *extra], check=False)
    except KeyboardInterrupt:
        sys.exit(130)
    sys.exit(result.returncode)
