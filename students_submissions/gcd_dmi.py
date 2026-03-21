def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the Euclidean algorithm (recursive, no loops).
    """
    # Type check
    if not isinstance(a, int) or not isinstance(b, int):
        print("Error: gcd() arguments must be integers.")
        return None

    # Handle zero cases
    if a == 0 and b == 0:
        print("Error: gcd(0, 0) is undefined.")
        return None

    # Make values non-negative
    a = abs(a)
    b = abs(b)

    # Base case
    if b == 0:
        return a

    # Recursive step
    return gcd(b, a % b)


# Test cases
print(gcd(54, 24))     # Expected output: 6
print(gcd(48, 18))     # Expected output: 6
print(gcd(101, 10))    # Expected output: 1
print(gcd(-48, 18))    # Expected output: 6
print(gcd(0, 5))       # Expected output: 5
print(gcd(0, 0))       # Expected output: None
print(gcd(7, 13))      # Expected output: 1

