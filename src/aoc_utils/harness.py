import sys
import time
import traceback
from collections.abc import Callable
from pathlib import Path
from textwrap import indent

from aoc_utils.fetch_input import fetch_input, get_date

NO_EXAMPLES_FLAG = "--no-examples"

Part = Callable[[list[str]], object]


def run(file_path: str, *parts: Callable[..., object]) -> None:
    """Run the parts on every non-empty example, then on the real input.

    Pass `solve_1, solve_2`, or a single `solve` that is called as
    `solve(fc)` and `solve(fc, True)`. A part that raises prints its
    traceback and the run continues; the script then exits with 1.
    """
    calls = _part_calls(parts)
    failed = False

    if NO_EXAMPLES_FLAG not in sys.argv[1:]:
        for n, example in example_files(Path(file_path)):
            lines = example.read_text().splitlines()
            failed |= _run_input(f"Example {n}", calls, lines)

    lines = fetch_input(file_path, verbose=False)
    failed |= _run_input("Input", calls, lines)

    if failed:
        sys.exit(1)


def examples_dir(solution: Path) -> Path:
    _, day = get_date(str(solution))
    return solution.parent / "examples" / f"d{day}"


def numbered_examples(solution: Path) -> list[tuple[int, Path]]:
    """All <n>.txt files in the solution's examples dir, sorted by n."""
    directory = examples_dir(solution)
    if not directory.is_dir():
        return []
    files = (p for p in directory.glob("*.txt") if p.stem.isdigit())
    return sorted((int(p.stem), p) for p in files)


def example_files(solution: Path) -> list[tuple[int, Path]]:
    """Numbered examples that have content."""
    return [(n, p) for n, p in numbered_examples(solution) if p.read_text().strip()]


def _part_calls(parts: tuple[Callable[..., object], ...]) -> list[Part]:
    if len(parts) == 1:
        (solve,) = parts
        return [lambda fc: solve(fc), lambda fc: solve(fc, True)]
    if len(parts) == 2:
        return list(parts)
    raise TypeError(f"run() takes 1 or 2 part functions, got {len(parts)}")


def _run_input(label: str, calls: list[Part], lines: list[str]) -> bool:
    """Print each part's answer under `label`, then their times and total.

    Returns True if any part raised.
    """
    print(label, flush=True)
    failed = False
    times = []
    for i, call in enumerate(calls, start=1):
        start = time.perf_counter()
        try:
            answer = call(lines)
        except Exception as e:  # noqa: BLE001 - report any solution error, keep going
            times.append(time.perf_counter() - start)
            print(f"  Part {i}: error", flush=True)
            # Skip this frame so the traceback starts in the solution.
            if e.__traceback__ is not None:
                e = e.with_traceback(e.__traceback__.tb_next)
            message = "".join(traceback.format_exception(e))
            print(indent(message, "    "), end="", file=sys.stderr, flush=True)
            failed = True
        else:
            times.append(time.perf_counter() - start)
            print(f"  Part {i}: {answer}", flush=True)
    parts = " + ".join(format_duration(t) for t in times)
    print(f"  Time: {parts} = {format_duration(sum(times))}", flush=True)
    return failed


def format_duration(seconds: float) -> str:
    """3 significant figures in µs, ms or s; minutes and seconds from 60 s up."""
    if seconds >= 60:
        minutes, secs = divmod(round(seconds), 60)
        return f"{minutes}m {secs}s"
    for unit, scale in (("s", 1), ("ms", 1e-3), ("µs", 1e-6)):
        if seconds >= scale:
            break
    value = seconds / scale
    decimals = 2 if value < 10 else 1 if value < 100 else 0
    return f"{value:.{decimals}f} {unit}"
