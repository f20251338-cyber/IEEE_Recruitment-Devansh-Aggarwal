# take input
n = int(input("Enter the number of rows: "))

# print right hypotenuse triangle
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * i)
