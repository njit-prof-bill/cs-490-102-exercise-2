def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the Euclidean algorithm (recursive; no loops).
    Returns None on invalid input.
    """
    if not isinstance(a, int) or not isinstance(b, int):
        print("Error: gcd(a, b) expects two integers.")
        return None

    if a == 0 and b == 0:
        print("Error: gcd(0, 0) is undefined.")
        return None

    a, b = abs(a), abs(b)

    if b == 0:
        return a

    return gcd(b, a % b)


# Test cases
print(gcd(54, 24))     # 6
print(gcd(48, 18))     # 6
print(gcd(101, 10))    # 1
print(gcd(-54, 24))    # 6
print(gcd(0, 5))       # 5
print(gcd(5, 0))       # 5
print(gcd(0, 0))       # None + error message
print(gcd(7, 13))      # 1
print(gcd(12, -8))     # 4
