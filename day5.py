import math


with open("input5.txt") as f:
    data = f.read().replace("[", "").replace("]", "").split()


def apply(n: int, instruction: str) -> int:
    s = str(n)

    match instruction[0]:
        case "*":
            return n * int(instruction[1:])
        case "/":
            return math.floor(n / int(instruction[1:]))

    match instruction:
        case "oct":
            return int(oct(n)[2:])
        case "bksp":
            return 0 if len(s) == 1 else int(s[:-1])

    if "->" in instruction:
        o, r = instruction.split("->")
        return int(s.replace(o, r))

    return int(s + instruction)


def part1():
    reached = set()

    for a in data:
        A = apply(0, a)
        reached.add(A)
        for b in data:
            B = apply(A, b)
            reached.add(B)
            for c in data:
                C = apply(B, c)
                reached.add(C)

    return sum(reached)




def part2():
    reached = set()
    mem = [0]

    while mem:
        n = mem.pop()

        if n in reached:
            continue

        reached.add(n)

        for instr in data:
            x = apply(n, instr)
            mem.append(x if x < 10000 else n)

    return sum(reached)


print("part 1: %s\npart 2: %s" % (part1(), part2()))
