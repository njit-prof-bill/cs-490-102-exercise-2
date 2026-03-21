def gcd(a: int, b: int) -> int
    """
    Calculate the greatest common divisor (GCD) of two integers a and b 
    using the Euclidean algorithm (recursive, no loops).
    """

    # Type Checking
    if not isinstance(a, int) or not isinstance(b, int):
        print("Error: Both inputs must be integers.")
        return None

    # Handle the undefined case gcd(0, 0)
    if a == 0 and b == 0:
        print("Error: GCD is undefined for a = 0 and b = 0.")
        return None

    # Normalize negatives
    a = abs(a)
    b = abs(b)

    # Base cse
    if b == 0;
        return a

    # Recursive case
    return gcd(b, a % b)


#Basic Test cases
print(gcd(48, 18)) # Expected: 6
print(gcd(17,13))) # Expected: 1 (both primes)
print(gcd(-48, 18)) # Expected: 6 (negative handling)
print(gcd(0, 5)) # Expected: 5
print(gcd(10, "a")) # Expected: Error + None
