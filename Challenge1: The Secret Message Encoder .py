def encode_sentence(sentence):
    words = sentence.split()
    encoded_words = []
    for i, word in enumerate(words, start=1):
        k = i % len(word)  # rotation amount
        rotated = word[-k:] + word[:-k]  # rotate right by k
        encoded_words.append(rotated)
    return " ".join(encoded_words)


def decode_sentence(sentence):
    words = sentence.split()
    decoded_words = []
    for i, word in enumerate(words, start=1):
        k = i % len(word)
        rotated = word[k:] + word[:k]  # rotate left by k (reverse)
        decoded_words.append(rotated)
    return " ".join(decoded_words)


# --- Main Program ---
choice = input("Do you want to Encode or Decode? (E/D): ").strip().upper()
sentence = input("Enter the sentence:\n").strip()

if choice == "E":
    print("\nEncoded Output:", encode_sentence(sentence))
elif choice == "D":
    print("\nDecoded Output:", decode_sentence(sentence))
else:
    print("Invalid choice! Please enter E for Encode or D for Decode.")
