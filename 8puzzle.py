import copy

goal = [[1,2,3],[4,5,6],[7,8,0]]

def manhattan(p):
    d=0
    for i in range(3):
        for j in range(3):
            v=p[i][j]
            if v: x,y=divmod(v-1,3); d+=abs(x-i)+abs(y-j)
    return d

def find0(p):
    for i in range(3):
        for j in range(3):
            if p[i][j]==0: return i,j

def neighbors(p):
    x,y=find0(p); n=[]
    for a,b in [(1,0),(-1,0),(0,1),(0,-1)]:
        if 0<=x+a<3 and 0<=y+b<3:
            q=copy.deepcopy(p)
            q[x][y],q[x+a][y+b]=q[x+a][y+b],q[x][y]
            n.append(q)
    return n

def qsort(lst): return lst if len(lst)<=1 else qsort([x for x in lst if manhattan(x)<manhattan(lst[0])])+[x for x in lst if manhattan(x)==manhattan(lst[0])]+qsort([x for x in lst if manhattan(x)>manhattan(lst[0])])

def solve(p):
    seen=[]; q=[p]
    while q:
        s=q.pop(0); [print(*r) for r in s]; print()
        if s==goal: return print("Solved!")
        seen.append(s); q+=qsort([n for n in neighbors(s) if n not in seen])

start=[[1,2,3],[4,0,6],[7,5,8]]
solve(start)
