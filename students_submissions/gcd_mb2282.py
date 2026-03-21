def gcd(a: int, b: int) -> int | None:
    """
    Calculate the greatest common divisor of two integers a and b
    using the Euclidean algorithm.
    """
    if not isinstance(a, int) or not isinstance(b, int):
        print("Error: gcd expects two integers.")
        return None

    a = abs(a)
    b = abs(b)

    if a == 0 and b == 0:
        print("Error: gcd is undefined for a = 0 and b = 0.")
        return None

    if b == 0:
        return a

    return gcd(b, a % b)


# Test cases
print(gcd(54, 24))   # Expected output: 6
print(gcd(48, 18))   # Expected output: 6
print(gcd(17, 13))   # Expected output: 1
print(gcd(-42, 56))  # Expected output: 14
print(gcd(0, 9))     # Expected output: 9
print(gcd(0, 0))     # Expected output: None (with error message)
print(gcd(12, -4))   # Expected output: 4
print(gcd("5", 10))  # Expected output: None (with error message)
