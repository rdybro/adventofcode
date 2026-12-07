from aoc import run

WAYPOINTS_PATTERN = "roygbv"


def data_parse(data: str):
    return list(data.strip())


def calculate_distance(from_index: int, to_index: int, length: int) -> int:
    distance = to_index - from_index
    if distance < 0:
        distance += length
    return distance


def part1(data):
    position = 0
    previous_waypoint = "r"
    for next_waypoint in data:
        if previous_waypoint == next_waypoint:
            position += len(WAYPOINTS_PATTERN)
        else:
            position += calculate_distance(
                WAYPOINTS_PATTERN.index(previous_waypoint),
                WAYPOINTS_PATTERN.index(next_waypoint),
                len(WAYPOINTS_PATTERN),
            )
            previous_waypoint = next_waypoint
    return position


def part2(data):
    remaining = list(data)
    position = 0
    previous_waypoint = "r"
    while remaining:
        if previous_waypoint in remaining:
            position += len(WAYPOINTS_PATTERN)
            remaining.remove(previous_waypoint)
        else:
            furthest_waypoint = ""
            furthest_waypoint_distance = 0
            for waypoint in dict.fromkeys(remaining):
                distance = calculate_distance(
                    WAYPOINTS_PATTERN.index(previous_waypoint),
                    WAYPOINTS_PATTERN.index(waypoint),
                    len(WAYPOINTS_PATTERN),
                )
                if distance > furthest_waypoint_distance:
                    furthest_waypoint = waypoint
                    furthest_waypoint_distance = distance
            position += furthest_waypoint_distance
            previous_waypoint = furthest_waypoint
            remaining.remove(furthest_waypoint)
    return position


if __name__ == "__main__":
    run(__file__, data_parse, part1, part2)
