leaves = [3, 5, 2, 9]   

def minimax(vals):
    left = min(vals[0], vals[1])   
    right = min(vals[2], vals[3])
    return max(left, right)       
best = minimax(leaves)
print("Best achievable value:", best)

if best == min(leaves[0], leaves[1]):
    print("Choose LEFT subtree")
else:
    print("Choose RIGHT subtree")
