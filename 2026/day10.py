from collections import deque


from aoc import run


def data_parse(data: str):
    grids = []
    grid = {}
    for y, line in enumerate(data.splitlines()):
        if not line:
            grids.append(grid)
            grid = {}
        else:
            for x, char in enumerate(line):
                grid[(x, y)] = char
    grids.append(grid)
    return grids


def start_bfs(x_start, y_start, grid):
    shortest_path = 9999
    queue = deque()
    queue.append((x_start, y_start, 0))
    visited = {(x_start, y_start)}
    while queue:
        x, y, steps = queue.popleft()
        if grid[(x, y)] == "S" and steps < shortest_path:
            shortest_path = steps
        elif grid[(x, y)] != "#":
            for x_new, y_new in ((x + 1, y), (x, y - 1), (x - 1, y), (x, y + 1)):
                if (x_new, y_new) in grid and (x_new, y_new) not in visited and steps < shortest_path:
                    queue.append((x_new, y_new, steps + 1))
                    visited.add((x_new, y_new))
    return shortest_path


def part1(data):
    result = 1
    for grid in data:
        grid_result = 0
        positions = [pos for pos, char in grid.items() if char == "@"]
        for position in positions:
            grid_result += start_bfs(position[0], position[1], grid)
        result *= grid_result
    return result


if __name__ == "__main__":
    run(__file__, data_parse, part1)
