import fractions


with open("input7.txt") as f:
    data = f.read().split("\n")


def part1():
    localdata = data[:]

    coords = {}
    failed = 0
    i = 0

    while len(localdata) > 0:
        if i >= len(localdata):
            i = 0

        solved = False
        line = localdata[i].split()
        curr = line[0]

        match line[2]:
            case "at":
                coords[curr] = [int(x) for x in line[3].split(",")]
                solved = True
            case "between":
                A = line[3]
                B = line[5]
                if A in coords and B in coords:
                    coords[curr] = [
                        (coords[A][0] + coords[B][0]) // 2,
                        (coords[A][1] + coords[B][1]) // 2,
                    ]
                    solved = True
            case _:
                other = line[4]
                if other in coords:
                    pos = coords[other]
                    relative = [int(x) for x in line[2].split(",")]
                    coords[curr] = [pos[0] + relative[0], pos[1] + relative[1]]
                    solved = True

        if solved:
            del localdata[i]
            failed = 0
        else:
            i += 1
            failed += 1
        if failed >= len(localdata):
            break

    return "%i,%i" % tuple(coords["SHOVEL"])


def part2():
    localdata = data[:]

    locations = set()
    rules = []

    for rawline in localdata:
        line = rawline.split()
        curr = line[0]

        match line[2]:
            case "at":
                x, y = [int(x) for x in line[3].split(",")]
                rules.append(("at", curr, x, y))
                locations.add(curr)
            case "between":
                rules.append(("between", curr, line[3], line[5]))
                locations.update([curr, line[3], line[5]])
            case _:
                dx, dy = [int(x) for x in line[2].split(",")]
                rules.append(("offset", curr, line[4], [dx, dy]))
                locations.update([curr, line[4]])

    unsolved = sorted(locations)

    def solve(axis):
        index = {v: i for i, v in enumerate(unsolved)}
        equations = []

        for rule in rules:
            row = [fractions.Fraction(0)] * len(unsolved)
            result = fractions.Fraction(0)

            match rule[0]:
                case "at":
                    n = rule[1]
                    row[index[n]] = 1
                    result = rule[2 + axis]
                case "offset":
                    A = rule[1]
                    B = rule[2]
                    offset = rule[3][axis]

                    row[index[A]] += 1
                    row[index[B]] -= 1

                    result = offset
                case "between":
                    curr = rule[1]
                    A = rule[2]
                    B = rule[3]

                    row[index[curr]] = 2
                    row[index[A]] = -1
                    row[index[B]] = -1

                    result = 0

            equations.append([row, result])

        row = 0

        for column in range(len(unsolved)):
            pivot = None

            for r in range(row, len(equations)):
                if equations[r][0][column] != 0:
                    pivot = r
                    break

            if pivot is None:
                continue

            equations[row], equations[pivot] = equations[pivot], equations[row]
            div = equations[row][0][column]

            equations[row][0] = [x / div for x in equations[row][0]]
            equations[row][1] /= div

            for r in range(len(equations)):
                if r != row:
                    factor = equations[r][0][column]

                    if factor != 0:
                        equations[r][0] = [a - factor * b for a, b in zip(equations[r][0], equations[row][0])]
                        equations[r][1] -= factor * equations[row][1]

            row += 1

        answer = {}

        for equation in equations:
            for i, v in enumerate(equation[0]):
                if v == 1:
                    answer[unsolved[i]] = equation[1]
            
        return answer

    xs = solve(0)
    ys = solve(1)

    return "%i,%i" % (int(xs.get("X", 0)), int(ys.get("X", 0)))


print("part 1: %s\npart 2: %s" % (part1(), part2()))
