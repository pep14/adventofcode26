def part1():
    with open("input1.txt") as f:
        data = f.read().split("\n")

    d = {key: data.count(key) for key in set(data)}
    k = [int(y) for y in sorted(d.keys(), key=lambda x: d[x])]
    return k[-1] * k[-2] * k[-3]


def part2():
    with open("input1.txt") as f:
            data = f.read().split("\n")
    
    d = {key: data.count(key) for key in set(data)}
    k = [int(y) for y in sorted(d.keys(), key=lambda x: d[x])]
    return k[0] * k[1] * k[2]


print("part 1: %s\npart 2: %s" % (part1(), part2()))
