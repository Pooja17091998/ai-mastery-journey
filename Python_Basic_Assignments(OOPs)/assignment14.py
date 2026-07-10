def roman_to_int(s: str) -> int:
    # Map each Roman numeral to its integer value
    roman_map = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    
    total = 0
    n = len(s)
    
    for i in range(n):
        current_value = roman_map[s[i]]
        
        # If there is a next character, check if it's larger than the current one
        if i + 1 < n and current_value < roman_map[s[i + 1]]:
            # Subtraction rule applies (e.g., IV -> subtract 1, then add 5 later)
            total -= current_value
        else:
            # Standard addition rule
            total += current_value
            
    return total

# --- Test Cases ---
numeral1 = "LVIII"
numeral2 = "MCMXCIV"

print(f"Roman: {numeral1} -> Integer: {roman_to_int(numeral1)}")
print(f"Roman: {numeral2} -> Integer: {roman_to_int(numeral2)}")