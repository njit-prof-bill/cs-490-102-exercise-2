

def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the Euclidean algorithm.
    """
    # Implement your solution here
    if(b==0):
        return a
    else:
        return gcd(b, a % b)
    pass

# Test cases
print(gcd(54, 24))  # Expected output: 6
print(gcd(48, 18))  # Expected output: 6
print(gcd(101, 10)) # Expected output: 1
print(gcd(3,7))     # Expected output 1
print(gcd(-10,20)) # Expected output: 10
