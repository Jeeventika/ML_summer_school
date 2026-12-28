# Exercise 2: Multiplication Table
# Generate the multiplication table of a given number from 1 to 10.
number = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")
