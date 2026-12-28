# Exercise 3: Sum of Even Numbers
# Calculate the sum of all even numbers between 1 and N.
n = int(input("Enter N: "))

if n < 1:
    print("Please enter a positive integer.")
else:
    total = 0

    for i in range(1, n + 1):
        if i % 2 == 0:
            total += i

    print("Sum of even numbers:", total)
