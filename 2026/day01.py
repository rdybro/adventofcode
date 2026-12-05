import argparse
import math
from collections import Counter

from aoc import get_example_input, get_input, get_year_and_day

YEAR, DAY = get_year_and_day(__file__)


def data_parse(data: str):
    return data.splitlines()


def part1(data):
    most_common_ids = Counter(data).most_common(3)
    return math.prod(int(key) for key, _ in most_common_ids)


def part2(data):
    least_common_ids = Counter(data).most_common()[: -3 - 1 : -1]
    return math.prod(int(key) for key, _ in least_common_ids)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "part",
        nargs="?",
        type=int,
        choices=[1, 2],
        help="only run this part (default: both)",
    )
    parser.add_argument("-e", "--example", action="store_true", help="use example-input")
    args = parser.parse_args()

    text = get_example_input(YEAR, DAY) if args.example else get_input(YEAR, DAY)
    data = data_parse(text)

    if args.part in (None, 1):
        print("Part 1:", part1(data))
    if args.part in (None, 2):
        print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
