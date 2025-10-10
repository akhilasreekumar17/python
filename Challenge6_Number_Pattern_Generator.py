# Number Pattern Generator

# Take input from user
n = int(input("Enter a number (n > 0): "))

# Upper half of pattern (1 to n)
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()

# Lower half of pattern (n-1 to 1)
for i in range(n - 1, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
