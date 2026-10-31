
# Hill Climbing Algorithm for 4-Queens Problem

# Function to calculate the attacking pairs
def calculate_cost(state):
    count = 0
    attacking_pairs = []

    for i in range(4):
        for j in range(i + 1, 4):

            # Check same row or diagonal
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                count += 1
                attacking_pairs.append((i, j))

    return count, attacking_pairs


# Generate all neighbouring states by swapping two queens
def generate_neighbours(state):
    neighbours = []

    for i in range(4):
        for j in range(i + 1, 4):
            new_state = state.copy()

            # Swap row positions
            new_state[i], new_state[j] = new_state[j], new_state[i]

            cost, pairs = calculate_cost(new_state)

            neighbours.append(((i, j), new_state, cost, pairs))

    return neighbours


# Hill Climbing Algorithm
def hill_climbing():

    # Given initial state
    current_state = [3, 1, 2, 0]
    iteration = 1

    print("HILL CLIMBING - 4 QUEENS PROBLEM")
    print("--------------------------------")

    while True:

        current_cost, current_pairs = calculate_cost(current_state)

        print("\nIteration:", iteration)
        print("Current State:", current_state)
        print("Current Cost:", current_cost)

        if current_cost == 0:
            print("\nGoal State Reached!")
            break

        neighbours = generate_neighbours(current_state)

        print("\nNeighbour States and Costs:")

        for pair, state, cost, pairs in neighbours:
            print("Swap", pair, "->", state,
                  "| Cost =", cost,
                  "| Attacking Pairs =", pairs)

        # Select minimum-cost neighbour
        best_neighbour = min(neighbours, key=lambda x: (x[2], x[0]))

        pair, next_state, next_cost, _ = best_neighbour

        print("\nSelected Swap:", pair)
        print("Selected Neighbour:", next_state)
        print("Minimum Neighbour Cost:", next_cost)

        # Stop if no better neighbour exists
        if next_cost >= current_cost:
            print("\nNo better neighbour found. Algorithm terminates.")
            break

        # Update current state
        current_state = next_state
        iteration += 1

    print("\nFinal State:", current_state)
    print("Final Cost:", calculate_cost(current_state)[0])


# Execute the algorithm
hill_climbing()
                                                                                                                                                                                                                                                                                                                                                                                     