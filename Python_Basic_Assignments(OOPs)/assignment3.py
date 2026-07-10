def fizz_buzz(n):
    result = []
    
    # We use range(1, n + 1) because Python ranges stop right BEFORE the last number.
    # To include 'n', we have to go to 'n + 1'.
    for i in range(1, n + 1):
        # Rule 1: Check if it's a multiple of both 3 and 5 first
        if i % 3 == 0 and i % 5 == 0:
            result.append("FizzBuzz")
        # Rule 2: Check if it's a multiple of 3
        elif i % 3 == 0:
            result.append("Fizz")
        # Rule 3: Check if it's a multiple of 5
        elif i % 5 == 0:
            result.append("Buzz")
        # Fallback: Just convert the number to a string and add it
        else:
            result.append(str(i))
            
    return result

# --- Test Case ---
target_number = 15
print(f"FizzBuzz up to {target_number}:\n{fizz_buzz(target_number)}")