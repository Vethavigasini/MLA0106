import itertools

cities = ["A", "B", "C", "D"]

dist = {
    ("A","B"): 10, ("A","C"): 15, ("A","D"): 20,
    ("B","C"): 35, ("B","D"): 25,
    ("C","D"): 30
}

def d(a, b):
    return dist.get((a,b), dist.get((b,a)))

start = "A"
others = [c for c in cities if c != start]

best_cost = float('inf')
best_path = None

for perm in itertools.permutations(others):
    path = [start] + list(perm) + [start]
    cost = sum(d(path[i], path[i+1]) for i in range(len(path)-1))

    if cost < best_cost:
        best_cost = cost
        best_path = path

print("Best Path:", " -> ".join(best_path))
print("Minimum Cost:", best_cost)
