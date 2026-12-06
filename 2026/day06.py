import argparse
from collections import defaultdict, deque

from aoc import get_example_input, get_input, get_year_and_day

YEAR, DAY = get_year_and_day(__file__)


def data_parse(data: str):
    graph = defaultdict(set)
    for line in data.strip().splitlines():
        node, rest = line.split("-")
        neighbours = rest.split(",")
        for neighbour in neighbours:
            graph[node].add(neighbour)
            graph[neighbour].add(node)
    return graph


def start_bfs(start, data, limit) -> int:
    queue = deque()
    queue.append((0, start))
    visited = {start}
    distance = 0
    while queue:
        distance, node = queue.popleft()
        if distance >= limit:
            return distance
        for neighbour in data[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((distance + 1, neighbour))
    return distance


def part1(data):
    light_distance = 99999
    light_id = None
    for light in data:
        new_distance = start_bfs(light, data, light_distance)
        if new_distance < light_distance:
            light_distance = new_distance
            light_id = light
    return light_id


def part2(data):
    return "N/A"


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
