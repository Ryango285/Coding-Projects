import heapq

def djikstra(graph, source, dest):
    distances = {x: float('inf') for x in graph}
    distances[source] = 0

    prev = {x: None for x in graph}
    pq = [(0, source)]

    while pq:
        dist, node = heapq.heappop(pq)

        if dist > distances[node]: continue
        print(dist, node)

        for newnode, weight in graph[node].items():
            newdist = dist+weight
            if newdist < distances[newnode]:
                distances[newnode] = newdist
                heapq.heappush(pq, (newdist, newnode))
                prev[newnode] = node
    
    print(pq)
    
    shortest_path = reconstruct(prev, source, dest)

    return shortest_path

def reconstruct(prev, source, dest):
    path = []
    current = dest
    while current != None:
        path.insert(0, current)
        current = prev[current]
    if path and path[0] == source:
        return path
    else:
        return []

graph = {}
N = int(input())
source = input()
dest = input()
for _ in range(N):
    node = input()
    graph[node] = {}
    edges = int(input())
    for _ in range(edges):
        neighbor, weight = input().split()
        graph[node][neighbor] = int(weight)

print(graph)

print(djikstra(graph, source, dest))