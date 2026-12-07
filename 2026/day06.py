from collections import defaultdict, deque

from aoc import run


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


if __name__ == "__main__":
    run(__file__, data_parse, part1)
