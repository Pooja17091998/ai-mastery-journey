def is_palindrome(s):
    # Step 1: Clean the string
    # We use a loop to keep a character only if it is alphanumeric (.isalnum())
    cleaned_chars = []
    for char in s:
        if char.isalnum():
            cleaned_chars.append(char.lower())
            
    # Combine the list of characters back into a single string
    cleaned_string = "".join(cleaned_chars)
    
    # Step 2: Check if the string matches its reverse
    # In Python, [::-1] is a brilliant shortcut that reads a string completely backwards
    return cleaned_string == cleaned_string[::-1]

# --- Test Cases ---
phrase1 = "A man, a plan, a canal: Panama"
phrase2 = "race a car"

print(f"Is '{phrase1}' a palindrome? -> {is_palindrome(phrase1)}")
print(f"Is '{phrase2}' a palindrome? -> {is_palindrome(phrase2)}")