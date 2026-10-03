def dfs(state, goal, visited, moves):

    # Check goal state
    if state == goal:
        return True

    visited.add(tuple(map(tuple, state)))

    # Find blank position
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                row, col = i, j

    directions = [
        (-1, 0, "Up"),
        (1, 0, "Down"),
        (0, -1, "Left"),
        (0, 1, "Right")
    ]

    for dr, dc, move in directions:

        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:

            new_state = [r[:] for r in state]

            # Move blank
            new_state[row][col], new_state[new_row][new_col] = \
                new_state[new_row][new_col], new_state[row][col]

            state_tuple = tuple(map(tuple, new_state))

            if state_tuple not in visited:

                moves.append(move)

                if dfs(new_state, goal, visited, moves):
                    return True

                moves.pop()

    return False


# -------------------------------
# Input Initial State
# -------------------------------

print("Enter Initial State:")

initial = []

for i in range(3):
    row = list(map(int, input().split()))
    initial.append(row)


# -------------------------------
# Input Goal State
# -------------------------------

print("\nEnter Goal State:")

goal = []

for i in range(3):
    row = list(map(int, input().split()))
    goal.append(row)


# -------------------------------
# DFS
# -------------------------------

visited = set()
moves = []

found = dfs(initial, goal, visited, moves)


# -------------------------------
# Output
# -------------------------------

if found:
    print("\nGOAL STATE REACHED")
    print("Moves:", " -> ".join(moves))
    print("Number of moves:", len(moves))

else:
    print("\nGOAL STATE NOT REACHED")
