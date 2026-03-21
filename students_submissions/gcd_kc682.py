def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the Euclidean algorithm.
    """

    # Edge case, both #'s are 0
    if a == 0 and b == 0:
        print("GCD undefined when both numbers are 0")
        return None

    a = abs(a)
    b = abs(b)

    if b == 0:
        return a

    return gcd(b, a % b)



print(f"gcd(54, 24) = {gcd(54, 24)}")      # Expected: 6
print(f"gcd(101, 10) = {gcd(101, 10)}")    # Expected: 1 
print(f"gcd(-48, 18) = {gcd(-48, 18)}")    # Expected: 6 
print(f"gcd(5, 0) = {gcd(5, 0)}")          # Expected: 5
print(f"gcd(0, 0) = {gcd(0, 0)}")          # Expected: None