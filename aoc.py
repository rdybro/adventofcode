import os
from pathlib import Path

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
