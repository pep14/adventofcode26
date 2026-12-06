from collections import defaultdict, deque


with open("input6.txt") as f:
    data = f.read().split("\n")


def create_graph():
    graph = defaultdict(list)

    for line in data:
        left, right = line.split("-")

        for node in right.split(","):
            graph[left].append(node)
            graph[node].append(left)

    return graph


def BFS(graph, start):
    queue = deque([start])
    been = {start}
    distances = {start: 0}

    while queue:
        node = queue.popleft()

        for neighbor in graph[node]:
            if neighbor not in been:
                been.add(neighbor)
                queue.append(neighbor)
                distances[neighbor] = distances[node] + 1

    return distances


def part1():
    graph = create_graph()

    bestNode = None
    bestDist = float("inf")

    for node in graph:
        distances = BFS(graph, node)
        dist = max(distances.values())

        if dist < bestDist:
            bestNode = node
            bestDist = dist

    return bestNode


def part2():
    graph = create_graph()

    corners = [node for node in graph if len(graph[node]) == 2]

    c1 = corners[0]
    d1 = BFS(graph, c1)

    c2 = max(corners, key=lambda x: d1[x])
    graphSize = d1[c2] + 1

    c3, c4 = [node for node in corners if node not in (c1, c2)]
    d3 = BFS(graph, c3)

    grid = {}

    for node in graph:
        a = d1[node]
        b = d3[node]

        x = (a + b - graphSize + 1) // 2
        y = a - x

        grid[node] = (x, y)

    known = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35)
    }

    transforms = [
        lambda x,y: ( x, y),
        lambda x,y: (-x, y),
        lambda x,y: ( x,-y),
        lambda x,y: (-x,-y),
        lambda x,y: ( y, x),
        lambda x,y: (-y, x),
        lambda x,y: ( y,-x),
        lambda x,y: (-y,-x),
    ]

    for transform in transforms:
        x1, y1 = transform(*grid["1"])
        x2, y2 = transform(*grid["2"])
        x3, y3 = transform(*grid["3"])

        dx = known["1"][0] - x1
        dy = known["1"][1] - y1

        if (x2 + dx, y2 + dy) == known["2"] and (x3 + dx, y3 + dy) == known["3"]:
            x, y = transform(*grid["2026"])
            return (x + dx, y + dy)


print("part 1: %s\npart 2: %s" % (part1(), part2()))
