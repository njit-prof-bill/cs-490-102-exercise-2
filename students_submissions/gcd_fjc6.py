def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the Euclidean algorithm.
    """
    # Implement your solution here

    #edge cases w/ errors
    #double 0s
    if a == 0 and b == 0:
        print("Error: Undefined (two 0's)")
        return None
    
    #remove sign
    a = abs(a)
    b = abs(b)
    
    #base case
    if b == 0:
        return a
    
    return gcd(b, a % b)

# Test cases
print(gcd(54, 24))  # Expected output: 6
print(gcd(48, 18))  # Expected output: 6
print(gcd(101, 10))  # Expected output: 1
print(gcd(-9, -81)) # Expected output: 9
print(gcd(0, 7))    # Expected output: 7
