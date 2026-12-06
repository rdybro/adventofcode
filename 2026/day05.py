import argparse
import math
from collections import deque

from aoc import get_example_input, get_input, get_year_and_day

YEAR, DAY = get_year_and_day(__file__)


def data_parse(data: str):
    return [item.removeprefix("[").removesuffix("]") for item in data.strip().split()]


def button_press(value: int, button: str) -> int:
    if button == "bksp":
        value_string = str(value)
        if len(value_string) > 1:
            return int(value_string[:-1])
        else:
            return 0
    elif button == "oct":
        return int(f"{value:o}")
    elif "->" in button:
        value_from, value_to = button.split("->")
        return int(str(value).replace(value_from, value_to))
    elif button.startswith("/"):
        return math.floor(value / int(button.removeprefix("/")))
    elif button.startswith("*"):
        return value * int(button.removeprefix("*"))
    elif value == 0:
        return int(button)
    else:
        return int(str(value) + button)


def part1(data):
    possible_numbers = set()
    queue = deque()
    for button in data:
        queue.append((0, 0, button))
    while queue:
        value, button_press_count, next_button_press = queue.popleft()
        new_value = button_press(value, next_button_press)
        possible_numbers.add(new_value)
        button_press_count += 1
        if button_press_count < 3:
            for button in data:
                queue.append((new_value, button_press_count, button))
    return sum(possible_numbers)


def part2(data):
    possible_numbers = set()
    queue = deque()
    for button in data:
        queue.append((0, button))
    while queue:
        key = queue.popleft()
        if key not in possible_numbers:
            possible_numbers.add(key)
            new_value = button_press(key[0], key[1])
            if new_value < 10000:
                for button in data:
                    queue.append((new_value, button))
    return sum({t[0] for t in possible_numbers})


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
