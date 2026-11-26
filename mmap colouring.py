
regions = ['A', 'B', 'C', 'D']
colors = ['Red', 'Green', 'Blue']
neighbors = {
    'A': ['B', 'C'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'D'],
    'D': ['B', 'C']
}
assigned = {}

def solve():
    if len(assigned) == len(regions):
        return True
    r = next(x for x in regions if x not in assigned)
    for color in colors:
        if all(assigned.get(n) != color for n in neighbors[r]):
            assigned[r] = color
            if solve():
                return True
            del assigned[r]
    return False

solve()
print(assigned)
