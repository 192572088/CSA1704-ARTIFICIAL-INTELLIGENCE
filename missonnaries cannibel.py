from collections import deque

start = (3,3,0,0,0)
goal = (0,0,3,3,1)
q = deque([(start, [])])
seen = set()

moves = [(1,0),(2,0),(0,1),(0,2),(1,1)]

def valid(s):
    m,c,M,C,b = s
    return 0 <= m <= 3 and 0 <= c <= 3 and \
           0 <= M <= 3 and 0 <= C <= 3 and \
           (m == 0 or m >= c) and (M == 0 or M >= C)

while q:
    s,path = q.popleft()
    if s in seen: continue
    seen.add(s)

    if s == goal:
        print(path + [s])
        break

    m,c,M,C,b = s
    for x,y in moves:
        if b == 0:
            ns = (m-x,c-y,M+x,C+y,1)
        else:
            ns = (m+x,c+y,M-x,C-y,0)

        if valid(ns):
            q.append((ns, path + [s]))
