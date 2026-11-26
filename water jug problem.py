from collections import deque

q = deque([((0,0), [])])
seen = set()

while q:
    (a,b), path = q.popleft()
    if (a,b) in seen: continue
    seen.add((a,b))

    if a == 2:
        print(path + [(a,b)])
        break

    states = [
        (4,b), (a,3), (0,b), (a,0),
        (a-min(a,3-b), b+min(a,3-b)),
        (a+min(b,4-a), b-min(b,4-a))
    ]

    for s in states:
        q.append((s, path + [(a,b)]))
