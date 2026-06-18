def get_unique_prime_factors(n):
    factors = []
    
    # Step 1: Check for the number 2 (the only even prime)
    if n % 2 == 0:
        factors.append(2)
        while n % 2 == 0:
            n = n // 2  # Uses floor division '//' to keep it as an integer
            
    # Step 2: Check for odd numbers starting from 3
    # We only need to check up to the square root of n
    factor = 3
    while factor * factor <= n:
        if n % factor == 0:
            factors.append(factor)
            while n % factor == 0:
                n = n // factor
        factor += 2  # Skip even numbers by adding 2 (3, 5, 7, 9...)

    # Step 3: If n is still greater than 2 left over, it must be prime itself
    if n > 1:
        factors.append(n)
        
    return factors

# --- Test Cases ---
number1 = 315
number2 = 24

print(f"Unique prime factors of {number1}: {get_unique_prime_factors(number1)}")
print(f"Unique prime factors of {number2}: {get_unique_prime_factors(number2)}")