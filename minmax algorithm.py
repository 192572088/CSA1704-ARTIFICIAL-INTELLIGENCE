
def minimax(tree, maximizing):
    if isinstance(tree, int):
        return tree

    scores = [minimax(x, not maximizing) for x in tree]

    if maximizing:
        return max(scores)
    return min(scores)

tree = [[3, 5, 2], [9, 1, 4]]
print("Best score:", minimax(tree, True))
