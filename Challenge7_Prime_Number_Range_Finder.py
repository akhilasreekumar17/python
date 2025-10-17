# Prime Number Range Finder

# Taking input from user
start = int(input("Enter the start of range: "))
end = int(input("Enter the end of range: "))

# Flag to track if any prime numbers are found
found = False

# Loop through each number in the range
for num in range(start, end + 1):
    if num > 1:  # Prime numbers are greater than 1
        for i in range(2, int(num ** 0.5) + 1):  # Check divisibility up to sqrt(num)
            if num % i == 0:
                break
        else:
            print(num)
            found = True

# If no primes found
if not found:
    print("No prime numbers in this range")
