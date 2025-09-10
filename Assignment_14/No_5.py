number= [12,32,65,3,9,70,0]
smallest = number[0]

for num in number:
    if num<smallest:
        smallest = num
print(f"The smallest number in the list is: {smallest}")
