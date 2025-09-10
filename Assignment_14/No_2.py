#Write a Python script to create a list of first N odd natural numbers.
n= int(input("enter a number :"))
natural_number= []
#without using list comprehension
for i in range(1,n+1):
    natural_number.append(i*2-1)

print("First", n, "odd natural numbers:", natural_number)
   
