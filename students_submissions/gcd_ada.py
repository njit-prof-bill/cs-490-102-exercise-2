def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the Euclidean algorithm
    """

    # Implement your solution here

    if (b == 0):
        return a
    elif (a < 0 or b < 0):
        print("Error: Number cannot be negative.")
        return None
    elif (a == 0 and b == 0):
        print("Error: Divisor of 0 is undefined.")
        return None
    else:
        return gcd(b, a % b)
    pass