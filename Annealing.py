import math
import random


def objective(x):
    return (x - 3) ** 2


def simulated_annealing(
    objective,
    initial_state,
    initial_temperature,
    cooling_rate,
    minimum_temperature,
    maximum_iterations,
    random_seed,
):
    rng = random.Random(random_seed)

    current_state = initial_state
    current_cost = objective(current_state)
    best_state = current_state
    best_cost = current_cost
    temperature = initial_temperature

    for _ in range(maximum_iterations):
        if temperature <= minimum_temperature:
            break

        candidate_state = current_state + rng.uniform(-1, 1)
        candidate_cost = objective(candidate_state)
        delta = candidate_cost - current_cost

        if delta < 0 or rng.random() < math.exp(-delta / temperature):
            current_state = candidate_state
            current_cost = candidate_cost

            if current_cost < best_cost:
                best_state = current_state
                best_cost = current_cost

        temperature *= cooling_rate

    return best_state, best_cost


def main():
    try:
        initial_state = float(input("Initial State: "))
        initial_temperature = float(input("Initial Temperature: "))
        cooling_rate = float(input("Cooling Rate (between 0 and 1): "))
        minimum_temperature = float(input("Minimum Temperature: "))
        maximum_iterations = int(input("Maximum Iterations: "))
        random_seed = int(input("Random Seed: "))

        if initial_temperature <= 0:
            raise ValueError("Initial temperature must be greater than 0.")
        if minimum_temperature < 0:
            raise ValueError("Minimum temperature cannot be negative.")
        if not 0 < cooling_rate < 1:
            raise ValueError("Cooling rate must be greater than 0 and less than 1.")
        if maximum_iterations < 0:
            raise ValueError("Maximum iterations cannot be negative.")

        best_state, best_cost = simulated_annealing(
            objective,
            initial_state,
            initial_temperature,
            cooling_rate,
            minimum_temperature,
            maximum_iterations,
            random_seed,
        )

        print(f"Best State (x): {best_state:.6f}")
        print(f"Minimum Function Value: {best_cost:.8f}")
    except ValueError as error:
        print("Input error:", error)


if __name__ == "__main__":
    main()