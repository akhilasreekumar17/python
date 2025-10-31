# Strong Number Checker

# Step 1: Take input from the user
num = int(input("Enter a number: "))

# Step 2: Store the original number for comparison
original = num
sum_factorials = 0

# Step 3: Loop through each digit
while num > 0:
    digit = num % 10       # extract last digit
    fact = 1
    
    # Step 4: Find factorial of the digit
    for i in range(1, digit + 1):
        fact *= i
    
    # Step 5: Add factorial to sum
    sum_factorials += fact
    
    num //= 10             # remove last digit

# Step 6: Check if sum of factorials equals original number
if sum_factorials == original:
    print(f"{original} is a Strong Number ")
else:
    print(f"{original} is not a Strong Number")
