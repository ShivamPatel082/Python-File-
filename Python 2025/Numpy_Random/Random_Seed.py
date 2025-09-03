import random

# Example with a fixed seed
random.seed(42)
print(random.random())  # Output: 0.6394267984578837
print(random.random())  # Output: 0.025010755153548016

# Example without a seed (results will vary)
random.seed()
print(random.random())
print(random.random())
