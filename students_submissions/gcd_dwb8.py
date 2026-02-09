def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the Euclidean algorithm (recursive, no loops).
    """

    # Type check
    if not isinstance(a, int) or not isinstance(b, int):
        print("Error: inputs must be integers.")
        return None

    # Handle the undefined case gcd(0, 0)
    if a == 0 and b == 0:
        print("Error: GCD is undefined for a = 0 and b = 0.")
        return None

    # Make numbers non-negative
    a = abs(a)
    b = abs(b)

    # Base case
    if b == 0:
        return a

    # Recursive case (Euclidean algorithm)
    return gcd(b, a % b)


# ---- Basic test cases ----
print(gcd(54, 24))    # Expected: 6
print(gcd(48, 18))    # Expected: 6
print(gcd(101, 10))   # Expected: 1
print(gcd(-42, 56))   # Expected: 14
print(gcd(0, 9))      # Expected: 9
print(gcd(0, 0))      # Expected: Error + None
