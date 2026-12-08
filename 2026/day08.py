from aoc import run


def data_parse(data: str):
    for line in data.strip().splitlines():
        if line.startswith("Seed: "):
            seed = line.split(" ")[1]
        elif line.startswith("Password start: "):
            start = int(line.split(" ")[2])
        elif line.startswith("Password length: "):
            length = int(line.split(" ")[2])
    return seed, start, length


def extend_seed(seed: str, n: int) -> str:
    parts = []
    for i in range(n + n - 2, n - 2, -1):
        parts.append(seed[i])
    return seed + "".join(parts)


def part1(data):
    seed, start, length = data
    n = 1
    while len(seed) < (start + length):
        seed = extend_seed(seed, n)
        n += 1
    return seed[start - 1 : start + length - 1]


if __name__ == "__main__":
    run(__file__, data_parse, part1)
