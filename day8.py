from math import sqrt, ceil


with open("input8.txt") as f:
    data = f.read().split()


def main(startOffset: int):
    seed = data[1]
    start = int(data[4]) + startOffset
    length = int(data[7])
    baseLength = len(seed)

    result = ""

    for pos in range(start, start + length):
        while pos > baseLength:
            diff = pos - baseLength

            D = sqrt(1 + 8 * diff)
            step = ceil((-1 + D) / 2)

            prev = baseLength + step * (step - 1) // 2
            pos = 2 * step - pos + prev

        result += seed[pos - 1]

    return result


print("part 1: %s\npart 2: %s" % (main(0), main(10**14)))
