# Sample list
sample_list = [1, 2, 3, 4, 2, 5, 2, 6, 7, 8, 2]

# Element to find
element_to_find = 2

# List to store indices of occurrences
indices = []

# Iterate through the list and record indices where the element is found
for index in range(len(sample_list)):
    if sample_list[index] == element_to_find:
        indices.append(index)

# Print the indices
print(f"Element {element_to_find} occurs at indices: {indices}")
