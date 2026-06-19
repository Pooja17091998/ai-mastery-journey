def two_sum(nums, target):
    # Dictionary to store the numbers we've seen and their index
    # Format -> { number: index }
    seen_numbers = {}
    
    for current_index, current_num in enumerate(nums):
        # Calculate what number we need to reach the target
        complement = target - current_num
        
        # Check if the needed number is already in our dictionary
        if complement in seen_numbers:
            # Return the index of the complement and the current index
            return [seen_numbers[complement], current_index]
            
        # If not found, store the current number and its index
        seen_numbers[current_num] = current_index
        
    return []  # Return empty list if no match is found

# --- Test Cases ---
nums_array = [2, 7, 11, 15]
target_val = 9

print(f"Array: {nums_array} | Target: {target_val}")
print(f"Indices of the two numbers: {two_sum(nums_array, target_val)}")