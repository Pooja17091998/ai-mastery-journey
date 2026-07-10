def longest_palindrome(s):
    if not s or len(s) < 1:
        return ""
        
    longest = ""
    
    # Helper function to expand outward from a given center
    def expand_around_center(left, right):
        # Keep expanding outward as long as we are inside boundaries 
        # and the characters on both sides match
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        # Return the valid palindrome substring found
        return s[left + 1:right]

    for i in range(len(s)):
        # Case 1: Odd length palindromes (e.g., "aba", center is 'b')
        palindrome_odd = expand_around_center(i, i)
        if len(palindrome_odd) > len(longest):
            longest = palindrome_odd
            
        # Case 2: Even length palindromes (e.g., "abba", center is between 'b' and 'b')
        palindrome_even = expand_around_center(i, i + 1)
        if len(palindrome_even) > len(longest):
            longest = palindrome_even
            
    return longest

# --- Test Cases ---
string1 = "babad"
string2 = "cbbd"

print(f"String: '{string1}' -> Longest Palindromic Substring: '{longest_palindrome(string1)}'")
print(f"String: '{string2}' -> Longest Palindromic Substring: '{longest_palindrome(string2)}'")