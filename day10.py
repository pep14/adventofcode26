from collections import defaultdict, deque
from heapq import heappop, heappush
from math import prod

with open("input10.txt") as f:
    data = f.read().split("\n\n")

DIRS = [(0, 1), (0, -1), (1, 0), (-1, 0)]


def parse_data(data):
    regions = []

    for item in data:
        region = defaultdict(list)

        for y, row in enumerate(item.split()):
            for x, c in enumerate(row):
                region[c].append((x, y))
        
        region["size"] = (x, y)
        regions.append(region)

    return regions


def BFS(region, start):
    been = {start}
    queue = deque([(start, 0)])  # (pos, dist)
    shelters = region["S"]
    paths = region["."]

    while queue:
        pos, dist = queue.popleft()
        x, y = pos

        if pos in shelters:
            return dist

        for dx, dy in DIRS:
            candidate = (x + dx, y + dy)

            if candidate not in been and (candidate in paths or candidate in shelters):
                been.add(candidate)
                queue.append((candidate, dist + 1))


def astar(region):
    starts = tuple(sorted(region["@"]))
    shelters = set(region["S"])
    paths = set(region["."]) | shelters | set(starts)

    dists = {shelter: 0 for shelter in shelters}
    queue = deque(shelters)

    while queue:
        x, y = queue.popleft()

        for dx, dy in DIRS:
            candidate = (x + dx, y + dy)

            if candidate in paths and candidate not in dists:
                dists[candidate] = dists[(x, y)] + 1
                queue.append(candidate)

    heuristic = lambda state: max(dists[pos] for pos in state)

    best = {starts: 0}
    heap = [(
        heuristic(state=starts),  # estimated cost (tiebreaker)
        0,                        # cost
        0,                        # count
        starts                    # state
    )]

    while heap:
        est, cost, count, state = heappop(heap)

        if best[state] != cost:
            continue

        if all(pos in shelters for pos in state):
            return cost

        for dx, dy in DIRS:
            temp_state = []

            for x, y in state:
                candidate = (x + dx, y + dy)

                if candidate in paths:
                    temp_state.append(candidate)
                else:
                    temp_state.append((x, y))

            next_state = tuple(sorted(temp_state))

            if next_state == state:
                continue

            new_cost = cost + 1
            old_cost = best.get(next_state)

            if old_cost is None or new_cost < old_cost:
                best[next_state] = new_cost
                heappush(heap, (
                    new_cost + heuristic(next_state),
                    new_cost,
                    count + 1,
                    next_state
                ))


def part1():
    regions = parse_data(data=data)

    instr_per_region = []

    for region in regions:
        total = 0

        for start in region["@"]:
            total += BFS(region=region, start=start)

        instr_per_region.append(total)

    return prod(instr_per_region)


def part2():
    regions = parse_data(data=data)

    return prod(astar(region=region) for region in regions)


print("part 1: %s\npart 2: %s" % (part1(), part2()))
