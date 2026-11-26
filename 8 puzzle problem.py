from collections import deque

def solve(start, goal):
    queue = deque([(start, [])])
    visited = set()

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path + [state]

        if state in visited:
            continue

        visited.add(state)

        zero = state.index(0)
        row = zero // 3
        col = zero % 3

        moves = []

        if row > 0:
            moves.append(zero - 3)   # Up
        if row < 2:
            moves.append(zero + 3)   # Down
        if col > 0:
            moves.append(zero - 1)   # Left
        if col < 2:
            moves.append(zero + 1)   # Right

        for move in moves:
            new_state = list(state)

            new_state[zero], new_state[move] = \
                new_state[move], new_state[zero]

            new_state = tuple(new_state)

            if new_state not in visited:
                queue.append((new_state, path + [state]))

    return None


start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

solution = solve(start, goal)

if solution:
    print("Solution found!")

    for state in solution:
        for i in range(0, 9, 3):
            print(state[i:i+3])
        print()
else:
    print("No solution")
