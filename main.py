import random

def roll_dice(n_rolls=1000):
    count_six = 0
    for _ in range(n_rolls):
        roll = random.randint(1, 6)  # Simulate a dice roll (1 to 6)
        if roll == 6:
            count_six += 1
    probability = count_six / n_rolls
    return probability

# Example: roll the dice 10,000 times
n = 10000
prob = roll_dice(n)
print(f"Estimated probability of rolling a 6 in {n} rolls: {prob:.4f}")
print("Theoretical probability of rolling a 6: 1/6 =", 1/6)
