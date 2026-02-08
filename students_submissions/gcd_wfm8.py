def gcd(a: int, b: int) -> int:
    """
    Calculate the Greatest Common Divisor (GCD) of two integers
    using the Euclidean algorithm.
    """
    while b != 0:
        a, b = b, a % b
    return abs(a)