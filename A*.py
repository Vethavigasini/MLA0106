import heapq

graph = {
    'A': {'B':1, 'C':4},
    'B': {'D':3, 'E':5},
    'C': {'F':2},
    'D': {'F':1, 'E':1},
    'E': {'F':2},
    'F': {}
}

heuristic = {'A':5, 'B':4, 'C':2, 'D':1, 'E':1, 'F':0}  
def astar(start, goal):
    pq = [(heuristic[start], 0, start, [start])]
    visited = []

    while pq:
        f, g, node, path = heapq.heappop(pq)
        visited.append(node)

        if node == goal:
            print("Expanded Order:", visited)
            print("Path:", " -> ".join(path))
            print("Total Cost:", g)
            return

        for nxt, w in graph[node].items():
            heapq.heappush(pq, (g+w+heuristic[nxt], g+w, nxt, path+[nxt]))

astar('A','F')
