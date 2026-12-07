import argparse
import os
from collections.abc import Callable
from pathlib import Path
from typing import Any

import requests


def get_year_and_day(file: str) -> tuple[int, int]:
    path = Path(file)
    year = int(path.parent.name)
    day = int(path.stem.removeprefix("day"))
    return year, day


def get_input(year, day):
    aoc_session_cookie = os.environ["AOC_SESSION_COOKIE"]
    root_path = Path(__file__).resolve().parent
    path = root_path / str(year) / "inputs" / f"day{day:02}.txt"
    if path.exists():
        return path.read_text(encoding="utf-8")
    response = requests.get(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={"User-Agent": "https://github.com/rdybro/adventofcode"},
        cookies={"session": aoc_session_cookie},
        timeout=10,
    )
    response.raise_for_status()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(response.text, encoding="utf-8")
    return response.text


def get_example_input(year, day):
    root_path = Path(__file__).resolve().parent
    path = root_path / str(year) / "inputs" / f"day{day:02}_example.txt"
    return path.read_text(encoding="utf-8")


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "part",
        nargs="?",
        type=int,
        choices=[1, 2],
        help="only run this part (default: both)",
    )
    parser.add_argument("-e", "--example", action="store_true", help="use example-input")
    return parser.parse_args()


def run(
    file: str,
    parse: Callable[[str], Any],
    part1: Callable[[Any], Any],
    part2: Callable[[Any], Any] | None = None,
) -> None:
    year, day = get_year_and_day(file)
    args = _parse_args()
    text = get_example_input(year, day) if args.example else get_input(year, day)

    if args.part in (None, 1):
        print("Part 1:", part1(parse(text)))
    if part2 is not None and args.part in (None, 2):
        print("Part 2:", part2(parse(text)))
