def top_k_frequent(nums, k):
    # Step 1: Count the frequency of each number
    count_map = {}
    for num in nums:
        count_map[num] = count_map.get(num, 0) + 1
        
    # Step 2: Create buckets where index represents the frequency
    # We need len(nums) + 1 buckets (index 0 to len(nums))
    buckets = [[] for _ in range(len(nums) + 1)]
    
    # Step 3: Group the numbers by their frequency
    for num, frequency in count_map.items():
        buckets[frequency].append(num)
        
    # Step 4: Scan buckets from right to left (highest frequency to lowest)
    result = []
    for i in range(len(buckets) - 1, 0, -1):
        for num in buckets[i]:
            result.append(num)
            # Stop as soon as we have collected K elements
            if len(result) == k:
                return result
                
    return result

# --- Test Cases ---
test_nums = [1, 1, 1, 2, 2, 3]
k_val = 2

print(f"Array: {test_nums} | K: {k_val}")
print(f"{k_val} most frequent elements: {top_k_frequent(test_nums, k_val)}")