from collections import deque

from aoc import run


def data_parse(data: str):
    lines = data.strip().splitlines()
    queue = deque()
    for line in lines:
        location, details = line.split(" ", 1)
        if " is at " in line:
            x, y = details.split("is at ")[1].split(",")
            queue.appendleft((location, "direct", x, y))
        elif " is between " in line:
            a, b = details.split("is between ")[1].split(" and ")
            queue.append((location, "between", a, b))
        else:
            a = details.split(" ")[-1]
            xy = details.split(" ")[1]
            queue.append((location, "relative", a, xy))
    return queue


def part1(data):
    queue = data
    locations = {}
    while "SHOVEL" not in locations:
        a, operation, b, c = queue.popleft()
        if a not in locations:
            if operation == "direct":
                locations[a] = (int(b), int(c))
            elif operation == "between" and b in locations and c in locations:
                x1, y1 = locations[b]
                x2, y2 = locations[c]
                x3 = ((x1 - x2) // 2) + x2 if x1 > x2 else ((x2 - x1) // 2) + x1
                y3 = ((y1 - y2) // 2) + y2 if y1 > y2 else ((y2 - y1) // 2) + y1
                locations[a] = (x3, y3)
            elif operation == "relative" and b in locations:
                x1, y1 = locations[b]
                x2, y2 = c.split(",")
                locations[a] = (int(x1) + int(x2), int(y1) + int(y2))
            else:
                queue.append((a, operation, b, c))
    x, y = locations["SHOVEL"]
    return f"{x},{y}"


if __name__ == "__main__":
    run(__file__, data_parse, part1)
