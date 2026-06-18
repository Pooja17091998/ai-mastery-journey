def contains_duplicate(nums):
    seen_numbers = set()
    for num in nums:
        if num in seen_numbers:
            return True
        seen_numbers.add(num)
    return False

# Test Cases
test_list_1 = [1, 2, 3, 1]
test_list_2 = [1, 2, 3, 4]

print(f"Testing list {test_list_1}: Result is -> {contains_duplicate(test_list_1)}")
print(f"Testing list {test_list_2}: Result is -> {contains_duplicate(test_list_2)}")