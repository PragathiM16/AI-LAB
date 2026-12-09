
# Game Tree
tree = [
    [[10, 9], [14, 18]],
    [[5, 4], [30, 3]]
]

# Alpha-Beta Pruning
def alphabeta(node, alpha, beta, is_max):

    if isinstance(node, int):
        print("Visited Leaf:", node)
        return node

    if is_max:
        value = float('-inf')

        for i, child in enumerate(node):
            value = max(value, alphabeta(child, alpha, beta, False))
            alpha = max(alpha, value)

            print("MAX:", value, "Alpha:", alpha)

            if alpha >= beta:
                print("Pruned Branch:", node[i+1:])
                break

        return value

    else:
        value = float('inf')

        for i, child in enumerate(node):
            value = min(value, alphabeta(child, alpha, beta, True))
            beta = min(beta, value)

            print("MIN:", value, "Beta:", beta)

            if alpha >= beta:
                print("Pruned Branch:", node[i+1:])
                break

        return value


# Initialize Alpha and Beta
alpha = float('-inf')
beta = float('inf')

print("Initial Alpha:", alpha)
print("Initial Beta:", beta)

# Find Optimal Value
result = alphabeta(tree, alpha, beta, True)

print("\nOptimal Value:", result)
print("Alpha-Beta Pruning Completed")
