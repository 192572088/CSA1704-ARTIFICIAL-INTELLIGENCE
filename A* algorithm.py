
import heapq

graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 1), ('E', 5)],
    'C': [('F', 2)],
    'D': [], 'E': [], 'F': []
}
h = {'A': 4, 'B': 3, 'C': 2, 'D': 2, 'E': 1, 'F': 0}

q = [(h['A'], 0, 'A', ['A'])]
while q:
    f, g, node, path = heapq.heappop(q)
    if node == 'F':
        print("Path:", path)
        print("Cost:", g)
        break
    for nxt, cost in graph[node]:
        ng = g + cost
        heapq.heappush(q, (ng + h[nxt], ng, nxt, path + [nxt]))
