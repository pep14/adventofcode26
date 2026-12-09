with open("input9.txt") as f:
    data = f.read().split()


def isInBounds(point: tuple, w, h):
    x, y = point

    return x >= 0 and y >= 0 and \
        x <  w and y <  h


def findEasyForced(grid):
    w, h = len(grid[0]), len(grid)

    def isObstruction(point: tuple):
        if not isInBounds(point, w, h):
            return True
        x, y = point

        return grid[y][x] == "#"


    def findConnection(point: tuple):
        x, y = point

        sides = [-1] * 4

        up = (x, y - 1)
        if not isObstruction(up):
            if grid[y - 1][x] in "|F7":
                sides[0] = 1
            elif grid[y - 1][x] == ".":
                sides[0] = 0
        down = (x, y + 1)
        if not isObstruction(down):
            if grid[y + 1][x] in "|LJ":
                sides[1] = 1
            elif grid[y + 1][x] == ".":
                sides[1] = 0
        left = (x - 1, y)
        if not isObstruction(left):
            if grid[y][x - 1] in "-FL":
                sides[2] = 1
            elif grid[y][x - 1] == ".":
                sides[2] = 0
        right = (x + 1, y)
        if not isObstruction(right):
            if grid[y][x + 1] in "-7J":
                sides[3] = 1
            elif grid[y][x + 1] == ".":
                sides[3] = 0

        match sides:
            case [1, 1, 0 | -1, 0 | -1] | [1 | 0, 1 | 0, -1, -1]:
                return "|"
            case [0 | -1, 0 | -1, 1, 1] | [-1, -1, 1 | 0, 1 | 0]:
                return "-"
            case [0 | -1, 1, 0 | -1, 1] | [-1, 1 | 0, -1, 1 | 0]:
                return "F"
            case [0 | -1, 1, 1, 0 | -1] | [-1, 1 | 0, 1 | 0, -1]:
                return "7"
            case [1, 0 | -1, 0 | -1, 1] | [1 | 0, -1, -1, 1 | 0]:
                return "L"
            case [1, 0 | -1, 1, 0 | -1] | [1 | 0, -1, 1 | 0, -1]:
                return "J"

    changed = True
    while changed:
        changed = False

        for y, row in enumerate(grid):
            for x, char in enumerate(row):
                if char == ".":
                    connection = findConnection((x, y))

                    if connection:
                        grid[y][x] = connection

        for y in range(h - 1, -1, -1):
            for x in range(w - 1, -1, -1):
                if grid[y][x] == ".":
                    connection = findConnection((x, y))
                    if connection:
                        grid[y][x] = connection
                        changed = True

    return grid


def part1():
    grid = findEasyForced(grid=[list(row) for row in data])

    total = 0
    costs = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13
    }

    for y, row in enumerate(grid):
        for x, char in enumerate(row):
            if char in costs:
                pos_factor = 1 + y + (x * 1000)
                total += costs[char] * pos_factor

    return total


def part2():
    ...


print("part 1: %s\npart 2: %s" % (part1(), part2()))
