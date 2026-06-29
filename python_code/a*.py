import heapq

def reconstruct(prev, start, end):
    path = []
    current = end
    while current != None:
        path.insert(0, current)
        current = prev[current]
    if path and path[0] == start:
        return path
    else:
        return []

def astar(graph, start, end):
    pq = [(0, start)]
    distances = {start:0}
    prev = {}
    prev[start] = None
    
    while pq:
        _, current = heapq.heappop(pq)

        if current == end:
            return reconstruct(prev, start, end)
        
        for offsetx, offsety in [(1,0),(-1,0),(0,1),(0,-1)]:
            neighbor = (current[0] + offsetx, current[1]+offsety)
            if 0 <= neighbor[0] < len(graph) and 0 <= neighbor[1] < len(graph[0]) and graph[neighbor[0]][neighbor[1]] == 0:
                new_dist = distances[current] + 1
                if neighbor not in distances or new_dist < distances[neighbor]:
                    prev[neighbor] = current
                    distances[neighbor] = new_dist
                    final_score = new_dist + abs(neighbor[0]-end[0]) + abs(neighbor[1]-end[1])
                    heapq.heappush(pq, (final_score, neighbor))
        
    return "not found"
    

rows = int(input())
graph = []
for _ in range(rows):
    graph.append(list(map(int, input().split())))
start = tuple(map(int, input().split()))
end = tuple(map(int, input().split()))

print(astar(graph, start, end))