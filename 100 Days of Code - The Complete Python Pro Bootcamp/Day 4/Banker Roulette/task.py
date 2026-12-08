import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
random_selection = random.randint(0, len(friends)-1)

# 1st option
print(random.choice(friends))

# 2nd option
print(friends[random_selection])

