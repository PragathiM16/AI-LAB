# A* Search using Manhattan Distance

initial = (1, 2, 3,
           4, 0, 6,
           7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

def manhattan(state):
    distance = 0

    for i in range(9):
        tile = state[i]

        if tile != 0:
            pos = goal.index(tile)

            row = i // 3
            col = i % 3
            goal_row = pos // 3
            goal_col = pos % 3

            distance += abs(row - goal_row)
            distance += abs(col - goal_col)

    return distance

def display(state):
    for i in range(0, 9, 3):
        print(state[i], state[i+1], state[i+2])
    print()

def successors(state):
    result = []
    blank = state.index(0)
    row = blank // 3
    col = blank % 3

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        r = row + dr
        c = col + dc

        if 0 <= r < 3 and 0 <= c < 3:
            pos = r * 3 + c
            new_state = list(state)
            new_state[blank], new_state[pos] = (
                new_state[pos], new_state[blank])
            result.append(tuple(new_state))

    return result

print("Initial State:")
display(initial)

print("Final State (Goal):")
display(goal)

open_list = [(manhattan(initial), 0, initial)]
g_score = {initial: 0}
parent = {initial: None}
closed = set()

while open_list:
    open_list.sort(key=lambda x: x[0])
    f, g, current = open_list.pop(0)

    if current in closed:
        continue

    if current == goal:
        break

    closed.add(current)

    for next_state in successors(current):
        new_g = g + 1

        if (next_state not in g_score or
                new_g < g_score[next_state]):

            g_score[next_state] = new_g
            parent[next_state] = current
            h = manhattan(next_state)
            open_list.append((new_g + h, new_g, next_state))

            if next_state in closed:
                closed.remove(next_state)
else:
    print("No solution found.")
    raise SystemExit

path = []
state = goal

while state is not None:
    path.append(state)
    state = parent[state]

path.reverse()

print("Solution Path:")
print("Number of moves:", len(path) - 1)

for i, state in enumerate(path):
    g = i
    h = manhattan(state)
    f = g + h

    print("Step", i, ": g =", g, "h =", h, "f =", f)
    display(state)