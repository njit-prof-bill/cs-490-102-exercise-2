def gcd(a: int, b: int) -> int:

    # Type checking
    if not isinstance(a, int) or not isinstance(b, int):
        print("Error: Both inputs must be integers.")
        return None

    # Handling zero cases
    if a == 0 and b == 0:
        print("Error: GCD is undefined when both numbers are zero.")
        return None

    # Handling negatives
    a = abs(a)
    b = abs(b)

    # Base case
    if b == 0:
        return a

    # Recursive case
    return gcd(b, a % b)


# -----------------
# Test cases
# -----------------
print(gcd(54, 24))     # Expected output: 6
print(gcd(48, 18))     # Expected output: 6
print(gcd(101, 10))    # Expected output: 1
print(gcd(-48, 18))    # Expected output: 6
print(gcd(0, 5))       # Expected output: 5
print(gcd(0, 0))       # Expected output: None
print(gcd(3.5, 10))    # Expected output: Error + None
