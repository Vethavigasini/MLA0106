graph = {
    'A': ['B','C'],
    'B': ['A','C','D'],
    'C': ['A','B','D'],
    'D': ['B','C']
}

colors = ['Red', 'Green', 'Blue']
solution = {}

def safe(node, color):
    for neighbor in graph[node]:
        if neighbor in solution and solution[neighbor] == color:
            return False
    return True

def color_map(nodes):
    if not nodes:
        return True

    node = nodes[0]
    for c in colors:
        if safe(node, c):
            solution[node] = c
            if color_map(nodes[1:]):
                return True
            solution.pop(node)
    return False

if color_map(list(graph.keys())):
    print("Coloring:", solution)
else:
    print("No solution found")
