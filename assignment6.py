def longest_common_prefix(strs):
    # If the list is empty, return an empty string
    if not strs:
        return ""
    
    # Take the first word as our base reference
    first_word = strs[0]
    
    # Loop through every character position of the first word
    for i in range(len(first_word)):
        char_to_match = first_word[i]
        
        # Check this character position against all other words
        for other_word in strs[1:]:
            # If we've reached the end of an other_word, OR the characters don't match
            if i == len(other_word) or other_word[i] != char_to_match:
                # Cut the first word right before this index and return it
                return first_word[:i]
                
    return first_word

# --- Test Cases ---
words1 = ["flower", "flow", "flight"]
words2 = ["dog", "racecar", "car"]

print(f"Words: {words1} -> Common Prefix: '{longest_common_prefix(words1)}'")
print(f"Words: {words2} -> Common Prefix: '{longest_common_prefix(words2)}'")