import argparse
import sys
from importlib.resources import files
from pathlib import Path

from aoc_utils.harness import examples_dir, numbered_examples
from aoc_utils.target import add_target_args, resolve_target


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="new-day",
        description="Create <year>/d<day>.py from the template, plus an empty example file.",
    )
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int)
    args = parser.parse_args()

    target = Path(f"{args.year}/d{args.day}.py")
    if target.exists():
        sys.exit(f"{target} already exists")

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(files("aoc_utils").joinpath("template.py").read_text())
    print(f"Created {target}")
    print(f"Created {new_example_file(target)}")


def new_example() -> None:
    parser = argparse.ArgumentParser(
        prog="new-example",
        description=(
            "Create the next empty example file for <year>/d<day>.py, "
            "or the last modified solution if no day is given."
        ),
    )
    add_target_args(parser)
    args = parser.parse_args()
    target = resolve_target(parser, args)

    existing = numbered_examples(target)
    if existing and not existing[-1][1].read_text().strip():
        print(f"{existing[-1][1]} (empty, reusing)")
    else:
        print(f"Created {new_example_file(target)}")


def new_example_file(solution: Path) -> Path:
    """Create an empty <n>.txt after the highest-numbered example."""
    existing = numbered_examples(solution)
    n = existing[-1][0] + 1 if existing else 1
    path = examples_dir(solution) / f"{n}.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch()
    return path
