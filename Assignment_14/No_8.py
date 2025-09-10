# Write a Python script to print distinct elements along with their frequencies of
#occurrence in the list.
n = [1, 25, 25, 3, 48, 48, 48, 50, 100, 69, 73, 74, 78, 78]
frequency = {}
for element in n:
    if element in frequency:
        frequency[element] += 1
    else:
        frequency[element] = 1
for element, freq in frequency.items():
    print(f"{element}: {freq}")
