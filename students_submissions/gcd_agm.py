def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the Euclidean algorithm.
    """
    # make sure int
    if not isinstance(a, int) or not isinstance(b, int):
        print("Error: Both arguments must be integers.")
        return None
    
    # if both numbers are zero
    if a == 0 and b == 0:
        print("Error: GCD is undefined when both numbers are 0.")
        return None
    
    # absolute value to handle negatives
    a = abs(a)
    b = abs(b)
    
    # Base case
    if b == 0:
        return a
    
    # Recursive case
    return gcd(b, a % b)

#test cases
print(gcd(54, 24))  # Expected output: 6
print(gcd(48, 18))  # Expected output: 6
print(gcd(101, 10))  # Expected output: 1
print(gcd(-101, 10))
print(gcd(5, 3))