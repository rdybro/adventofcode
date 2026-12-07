import math
from collections import Counter

from aoc import run


def data_parse(data: str):
    return data.splitlines()


def part1(data):
    most_common_ids = Counter(data).most_common(3)
    return math.prod(int(key) for key, _ in most_common_ids)


def part2(data):
    least_common_ids = Counter(data).most_common()[: -3 - 1 : -1]
    return math.prod(int(key) for key, _ in least_common_ids)


if __name__ == "__main__":
    run(__file__, data_parse, part1, part2)
