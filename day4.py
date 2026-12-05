with open("input4.txt") as f:
    data = f.read().split("\n")


def sliceable(barcode, slice) -> bool:
    for k in range(slice):
        known = None

        for i in range(k, len(barcode), slice):
            char = barcode[i]
            if char == "?":
                continue
            if known is None:
                known = char
            elif char != known:
                return False

    return True


def part1():
    total = 0

    for barcode in data:
        for slice in range(1, len(barcode) + 1):
            if sliceable(barcode, slice):
                total += slice
                break

    return total


def part2():
    barcode = "".join(data)

    for slice in range(1, len(barcode) + 1):
        if sliceable(barcode, slice):
            return slice


print("part 1: %s\npart 2: %s" % (part1(), part2()))
