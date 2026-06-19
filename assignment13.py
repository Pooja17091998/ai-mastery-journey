def intersection(nums1, nums2):
    # Method 1: The Manual Set Lookup Approach
    set1 = set(nums1)
    result = set()
    
    for num in nums2:
        if num in set1:
            result.add(num)
            
    return list(result)

def intersection_shortcut(nums1, nums2):
    # Method 2: The elegant Python shortcut using the '&' (intersection) operator
    return list(set(nums1) & set(nums2))

# --- Test Cases ---
array1 = [1, 2, 2, 1, 3]
array2 = [2, 2, 3, 4]

print(f"Array 1: {array1}")
print(f"Array 2: {array2}")
print(f"Common Elements (Manual): {intersection(array1, array2)}")
print(f"Common Elements (Shortcut): {intersection_shortcut(array1, array2)}")