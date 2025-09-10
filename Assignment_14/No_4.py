# Write a Python script to find the greatest number in a given list of numbers.
numbers = [12, 45, 67, 23, 89, 34]
greatest = numbers[0]
for num in numbers:
    if num > greatest:
        greatest = num
print(f"The greatest number in the list is: {greatest}")
