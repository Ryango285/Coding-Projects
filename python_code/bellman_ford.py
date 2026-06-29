def bellman_ford(graph, source, destination):
    distances = {x: float("inf") for x in graph}
    distances[source] = 0
    prev = {x: None for x in graph}

    for _ in range(len(graph)-1):
        for currentnode in graph:
            for newnode, weight in graph[currentnode].items():
                if distances[currentnode] + weight < distances[newnode]:
                    distances[newnode] = distances[currentnode] + weight
                    prev[newnode] = currentnode

    for u in graph:
        for v, weight in graph[u].items():
            if distances[u] + weight < distances[v]:
                raise ValueError("Negative weight cycle error.")
    
    return distances[destination]

graph = {}
N, M = list(map(int, input().split()))
for _ in range(M):
    a, b, w = list(map(int, input().split()))
    if a not in graph:
        graph[a] = {}
    if b not in graph:
        graph[b] = {}
    graph[a][b] = w

print(bellman_ford(graph, 1, N))