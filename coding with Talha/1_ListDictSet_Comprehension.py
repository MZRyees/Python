"""
A comprehension is a short way to create a new list, dictionary, or set.
It loops through items in an existing collection and, if needed, skips some items or changes their values.
Multiple loops can also be written together, with the leftmost loop running first.
"""
nums = range(1, 11)
# Create a list containing the square of each number.
squares = [n**2 for n in nums]
# Create a list that keeps only the even numbers.
evens = [n for n in nums if n % 2 == 0]
# Create a list that labels each number as even or odd.
labels = ["even" if n % 2 == 0 else "odd" for n in nums]
# Create a dictionary where each key maps to its cube, stopping at 5.
cubes = {n: n**3 for n in nums if n <= 5}
# Create a set containing the unique lengths of the words.
lengths = {len(w) for w in ["apple", "fig", "kiwi", "plum", "pear"]}
# Create a multiplication table as a list of lists.
matrix = [[r * c for c in range(1, 4)] for r in range(1, 4)]
# Flatten the matrix into one list of all its values.
flat = [x for row in matrix for x in row]

print("squares:", squares)
print("evens:", evens)
print("labels:", labels[:4])
print("cubes:", cubes)
print("lengths:", sorted(lengths))
print("matrix:", matrix)
print("flat:", flat)