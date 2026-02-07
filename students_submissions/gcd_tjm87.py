def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the Euclidean algorithm.
    """
    # Error handling: inputs must be integers
    if not isinstance(a, int) or not isinstance(b, int):
        print("Error: Both inputs must be integers.")
        return None

    # Error handling: GCD is undefined for both values being zero
    if a == 0 and b == 0:
        print("Error: GCD is undefined.")
        return None

    # Base case
    if b == 0:
        return abs(a)

    return gcd(b, a % b)
print(gcd(54, 24))  # Expected output: 6
print(gcd(48, 18))  # Expected output: 6
print(gcd(101, 10))  # Expected output: 1