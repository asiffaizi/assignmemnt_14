number= [5,52,68,78,90,100,'hello','world',112]
print("List before removing non-integer values",number)
n=[]

for num in number:
    if type(num)==int:
        n.append(num)
print(f"List after removing non-integer values: {n}")
