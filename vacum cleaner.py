grid = [
    ['D','C','D'],
    ['C','D','C'],
    ['C','C','D']
]

pos = [0, 0]   
def dirty_cells():
    return [(r, c) for r in range(3) for c in range(3) if grid[r][c] == 'D']

while dirty_cells():
    r, c = dirty_cells()[0]      
    pos[0], pos[1] = r, c
    grid[r][c] = 'C'
    print("Cleaned:", (r, c))

print("All cells cleaned!")
