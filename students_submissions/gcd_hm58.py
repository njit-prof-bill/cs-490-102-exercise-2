def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the Euclidean algorithm.
    """
    if type(a) !=int or type(b) != int:
        print("Error:you need to add intergers only")
        return None
    

    if a==0 and b==0:
        print("Error:you cant have both number as zero try again")
        return None
    
    a= abs(a)
    b= abs(b)

    if a==0:
        return b 
    if b==0:
        return a
    return gcd(b, a % b)

# Example usage:
print(gcd(54, 24))  # Expected output: 6
print(gcd(48, 18))  # Expected output: 6
print(gcd(101, 10))  # Expected output: 1

