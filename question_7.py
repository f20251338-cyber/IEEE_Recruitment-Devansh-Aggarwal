import random

# Generate a pool of numbers
pool = list(range(1, 21))  # numbers 1 to 20

# Randomly create list1 and list2
list1 = random.choices(pool, k=10)   # 10 elements
list2 = random.choices(pool, k=10)

# Add some guaranteed common elements
common = random.sample(pool, 3)  # 3 elements in common
list1.extend(common)
list2.extend(common)

# Shuffle lists
random.shuffle(list1)
random.shuffle(list2)

# Print lists
print("List 1:", list1)
print("List 2:", list2)

# Intersection (unique)
intersection = list(set(list1) & set(list2))
print("Intersection (unique elements):", intersection)

