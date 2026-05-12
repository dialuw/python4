# Task 10: Module Alias

import random as rnd

# Generate random integer from 1 to 100
random_number = rnd.randint(1, 100)

print(f"Random integer from 1 to 100: {random_number}")

# Generate multiple random numbers for demonstration
print("\nMore random numbers:")
for i in range(5):
    print(f"  {i+1}: {rnd.randint(1, 100)}")