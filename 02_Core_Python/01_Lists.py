# Module -1 Lists
# 1. What is a List?
# A list is a collection that allows you to store multiple values in a single variable.
# In JavaScript, the closest equivalent is an Array.
# eg: fruits = ["Apple", "Banana", "Orange"]

# 2. Important characteristics of lists
# Python lists have four important characteristics:
# 1. Ordered: Elements maintain their insertion order.
# 2. Mutable: You can modify elements after creating the list.
# 3. Allows duplicates: The same value can appear multiple times.
# 4. Allows different data types: A single list can contain strings, integers, floats, and even other lists.


# 3. Accessing list elements
# You can access elements using their index.
# Python indexing starts at 0, just like JavaScript arrays.

fruits = ["Apple", "Banana", "Orange"]
print(fruits[0])

# using negative indexing
print(fruits[-1])
print(fruits[-3])

# 4. Modifying list elements
fruits[1] = "mango"

print(fruits)

# 5. Adding elements
# append() - adds an element at end
fruits.append("Grapes")
print(f"append {fruits}")

# insert() - adds an element at specific index
fruits.insert(1, "Guva")
print(f"insert: {fruits}")

# extend() - adds multiple elements
fruits.extend(["Orange", "Mango"])
print(f"extend: {fruits}")

# 6. Removing elements
# remove() - Removes an element by value
vegies = ["carrot", "beans", "beetroot", "beans"]
vegies.remove("beans")
print(f"remove: {vegies}")

# pop() - Removes an element by index
vegies.pop(1)
print(f"pop: {vegies}")

# del - deletes an element using its index
del vegies[0]
print(f"del: {vegies}")

# Module -2 List Slicing

# 1. Basic Slicing Syntax
# list[start : stop : step]
numbers = [10, 20, 30, 40, 50, 60]
print(numbers[1:4])

# 2. Omiting start and Stop
print(numbers[:3]) # Select first three numbers
print(numbers[2:]) # From index 2 to end
print(numbers[:])  # Entire list(Shallow Copy)

# 3. Using negative indexes - negative index starts from end
print(f"neg {numbers[-3:]}")

# 4. Using step
# Step controls how many positions Python skips.
print(numbers[::2]) # Selects every 2nd element

# Reverse a list using a negative step
print(numbers[::-1])

# 5. Important: Slicing does not modify the original list
# Slicing creates a new list (a shallow copy).
result = numbers[1:3]

print(result)
print(numbers)



