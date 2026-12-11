from aoc import run


def data_parse(data: str):
    array = []
    for line in data.strip().splitlines():
        string = line.removeprefix("acc = ")
        string_split = string.split(" ", 3)
        operator = string_split[1]
        if operator == "+":
            value = string_split[2]
        elif operator == "-":
            value = string_split[0]
        if string_split[-1].startswith("if acc "):
            condition_split = string_split[-1].removeprefix("if acc ").split(" ")
            condition = condition_split[0]
            condition_value = condition_split[1]
        else:
            condition = None
            condition_value = 0
        array.append((operator, int(value), condition, int(condition_value)))
    return array


def part1(data):
    acc = 2026
    for operator, value, condition, condition_value in data:
        if (
            (not condition)
            or (condition == "<" and acc < condition_value)
            or (condition == ">" and acc > condition_value)
        ):
            if operator == "+":
                acc += value
            elif operator == "-":
                acc = value - acc
    return acc


if __name__ == "__main__":
    run(__file__, data_parse, part1)
