def to_camel_case(text):
    # Split the string into words based on spaces
    words = text.split()
    
    # If the input string was empty, return an empty string
    if not words:
        return ""
    
    # Keep the first word lowercase
    camel_case_words = [words[0].lower()]
    
    # Loop through the rest of the words and capitalize them
    for word in words[1:]:
        camel_case_words.append(word.capitalize())
        
    # Join all words together with absolutely no spaces
    return "".join(camel_case_words)

# --- Test Cases ---
phrase1 = "convert this string to camel case"
phrase2 = "AI mastery journey"

print(f"Original: '{phrase1}' -> CamelCase: '{to_camel_case(phrase1)}'")
print(f"Original: '{phrase2}' -> CamelCase: '{to_camel_case(phrase2)}'")