def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the Euclidean algorithm.
    """
    # Implement your solution here
    if type(a) is not int or type(b) is not int:
        print("ERROR: Both of the inputs must be integers.")
        return None
    
    if b == 0:
        return a

    if a == 0 and b == 0:
        print("ERROR: GCD doesn't exist when a = 0 and b = 0.")
        return None

    a = abs(a)
    b = abs(b)

    return gcd(b, a % b)

print(gcd(24, 18))
gcd(10.5, 5)
gcd("abc", 3)
print(gcd(54, -24))
print(gcd(0, -25))
print(gcd(54, 24))  # Expected output: 6
print(gcd(48, 18))  # Expected output: 6
print(gcd(101, 10))  # Expected output: 1