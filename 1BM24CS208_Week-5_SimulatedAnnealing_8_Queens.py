
import random
import math

# Calculate the number of attacking pairs
def calculate_cost(state):
    cost = 0

    for i in range(8):
        for j in range(i + 1, 8):

            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                cost += 1

    return cost


# Simulated Annealing Algorithm
def simulated_annealing():

    random.seed(1)

    # Generate random initial state
    current = [random.randrange(8) for _ in range(8)]

    T = 10.0
    cooling_rate = 0.99
    min_temperature = 0.001

    initial = current.copy()

    print("SIMULATED ANNEALING - 8 QUEENS PROBLEM")
    print("--------------------------------------")

    print("Initial State:", current)
    print("Initial Cost:", calculate_cost(current))

    iteration = 0

    while T > min_temperature and calculate_cost(current) != 0:

        # Generate a random neighbour
        neighbour = current.copy()

        col = random.randrange(8)
        old_row = neighbour[col]

        new_row = random.randrange(7)

        if new_row >= old_row:
            new_row += 1

        neighbour[col] = new_row

        # Calculate current and neighbour costs
        current_cost = calculate_cost(current)
        next_cost = calculate_cost(neighbour)

        # Calculate energy difference
        delta_E = current_cost - next_cost

        # Accept or reject the neighbour
        if delta_E > 0:
            current = neighbour

        else:
            probability = math.exp(delta_E / T)
            r = random.random()

            if r < probability:
                current = neighbour

        # Decrease temperature
        T = T * cooling_rate

        iteration += 1

    print("\nFinal State:", current)
    print("Final Cost:", calculate_cost(current))
    print("Total Iterations:", iteration)

    if calculate_cost(current) == 0:
        print("\nGoal State Reached!")
    else:
        print("\nTemperature became very low.")

    # Display the chessboard
    print("\nFinal Chessboard:")

    for row in range(8):
        for col in range(8):
            if current[col] == row:
                print("Q", end=" ")
            else:
                print("-", end=" ")
        print()


# Execute the algorithm
simulated_annealing()
