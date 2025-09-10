#Write a Python script to create a list of first N natural numbers.
n= int(input("enter a number :"))
natural_number= []
#without using list comprehension
for i in range(1,n+1):
    natural_number.append(i)
#using list comprehension
#natural_number = list(range(1, n + 1))
print("First", n, "natural numbers:", natural_number)
   
