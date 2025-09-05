# Take paragraph input (max 100 words)
paragraph = input("Enter a paragraph (max 100 words): ")

# Split into words (limit to 100)
words = paragraph.split()[:100]

# Find palindromes (case-insensitive, ignoring punctuation)
palindromes = []
for word in words:
    cleaned = ''.join(ch.lower() for ch in word if ch.isalnum())  # remove punctuation
    if cleaned and cleaned == cleaned[::-1]:
        palindromes.append(word)

# Print result
if palindromes:
    print("Palindromes found:", *palindromes)
else:
    print(0)
