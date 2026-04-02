# Python Program: Chain-of-Thought Prompting Demonstration
# Application: Simple Math Reasoning

# Function to simulate Chain-of-Thought reasoning
def solve_problem():
    print("CHAIN-OF-THOUGHT PROMPTING DEMONSTRATION\n")

    print("Question:")
    print("If a train travels 60 km in 1 hour, how far will it travel in 3.5 hours?\n")

    print("Step-by-step reasoning:")

    speed = 60  # km per hour
    time = 3.5  # hours

    print("Step 1: Speed of train = 60 km per hour")
    print("Step 2: Time travelled = 3.5 hours")
    print("Step 3: Distance = Speed × Time")

    distance = speed * time

    print("Step 4: Distance = 60 × 3.5")
    print("Step 5: Distance =", distance, "km")

    print("\nFinal Answer:", distance, "km")


# Run the program
if __name__ == "__main__":
    solve_problem()