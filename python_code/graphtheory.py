graph = {
    # 1: {1, 2, 3, 4},
    # 2: {1, 5, 6},
    # 3: {1, 4, 5},
    # 4: {1, 3},
    # 5: {2, 3, 6},
    # 6: {2, 5},
}

while True:
    node = int(input())
    if node == "#":
        break
    graph[node] = list(map(int, input().split()))

print(graph)