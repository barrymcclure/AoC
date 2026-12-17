from collections import defaultdict, deque

with open("../input.txt", "r") as source:
    data = [line.strip() for line in source]
    # build an adjanceny list


# breadth first search
def bfs(vertex):
    q = deque([(0, vertex)])
    temp = {}
    while q:
        depth, v = q.popleft()
        if v in temp:
            continue
        temp[v] = depth
        for y in graph[v]:
            q.append((depth + 1, y))
    # print(f"bfs result is {temp}")
    return temp


graph = defaultdict(list)

for v in data:
    vertex, edges = v.split("-")
    edges = edges.split(",")

    for e in edges:
        graph[vertex].append(e)
        graph[e].append(vertex)

corners = []
trees = []
for v in graph:
    if len(graph[v]) == 2:
        corners.append(v)
        trees.append(bfs(v))
for v in graph:
    if all(tree[v] == trees[0][v] for tree in trees):
        print(v)
# print(trees)
know_coord = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
# know_coord = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
possibilities = {idx: [] for idx in range(4)}
for idx in range(4):
    for x in range(100):
        for y in range(100):
            ok = True
            for vertex, (xx, yy) in know_coord.items():
                dname = abs(x - xx) + abs(y - yy)
                if dname != trees[idx][vertex]:
                    # print(f"{trees[idx][vertex]}")
                    ok = False
            if ok:
                possibilities[idx].append((x, y))
for x in range(100):
    for y in range(100):
        ok = True
        for idx in range(4):
            d_idx = abs(x - possibilities[idx][0][0]) + abs(
                y - possibilities[idx][0][1]
            )
            if d_idx != trees[idx]["2026"]:
                # if d_idx != trees[idx]["7"]:
                ok = False
        if ok:
            # print(f"{d_idx} is {trees[idx]['7']}")
            print(f"{x},{y}")
