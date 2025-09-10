#Write a Python script to create a list of first N even natural numbers.
n= int(input("enter a number :"))
natural_number= []
#without using list comprehension
for i in range(1,n+1):
    natural_number.append(i*2)

print("First", n, "even natural numbers:", natural_number)
   
