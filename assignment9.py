def group_anagrams(strs):
    # Create an empty dictionary to hold our groups
    anagram_map = {}
    
    for word in strs:
        # 1. Sort the characters of the word alphabetically.
        # sorted("eat") returns ['a', 'e', 't']
        sorted_word = sorted(word)
        
        # 2. Join the characters back into a string to use as a dictionary key
        # "".join(['a', 'e', 't']) returns "aet"
        key = "".join(sorted_word)
        
        # 3. If this key isn't in our map yet, initialize it with an empty list
        if key not in anagram_map:
            anagram_map[key] = []
            
        # 4. Append the original word to the matching group
        anagram_map[key].append(word)
        
    # Return just the grouped lists (the values of our dictionary)
    return list(anagram_map.values())

# --- Test Case ---
word_list = ["eat", "tea", "tan", "ate", "nat", "bat"]

print(f"Original list: {word_list}\n")
print(f"Grouped Anagrams:\n{group_anagrams(word_list)}")