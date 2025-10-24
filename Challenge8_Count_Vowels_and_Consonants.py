

# Step 1: Take string input from the user
text = input("Enter a string: ")

# Step 2: Convert the text to lowercase for easy comparison
text = text.lower()

# Step 3: Initialize counters
vowels = 0
consonants = 0

# Step 4: Define the set of vowels
vowel_set = "aeiou"

# Step 5: Loop through each character in the string
for ch in text:
    if ch.isalpha():  # Consider only alphabetic characters
        if ch in vowel_set:
            vowels += 1
        else:
            consonants += 1

# Step 6: Display results
print("Vowels:", vowels)
print("Consonants:", consonants)
