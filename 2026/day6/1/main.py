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
# print(trees)
for v in graph:
    # print([tree[v] for tree in trees])
    # print(f"the 'test' depth: {trees[0][v]}")
    if all(tree[v] == trees[0][v] for tree in trees):
        print(v)
