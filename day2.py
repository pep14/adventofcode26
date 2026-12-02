with open("input2.txt") as f:
    data = f.read()

C = "roygbv"


def part1():
    curr  = 0
    total = 0

    for instruction in data:
        t = C.index(instruction)
        d = (t - curr) % 6
        if d == 0:
            d = 6

        total += d
        curr = t

    return total


def part2():
    curr  = 0
    total = 0

    counts = [data.count(c) for c in C]

    while sum(counts) > 0:
        bd = -1
        bc = 0

        for i in range(6):
            if counts[i] > 0:
                d = (i - curr) %6
            else:
                continue
            if d == 0:
                d = 6
            if d > bd:
                bd = d
                bc = i

        total += bd
        curr = bc
        counts[bc] -= 1

    return total


print("part 1: %s\npart 2: %s" % (part1(), part2()))
