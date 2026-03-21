def gcd(a: int, b: int) -> int:
    # Handle negative numbers
    a, b = abs(a), abs(b)

    # Edge case: gcd(0, 0) is undefined
    if a == 0 and b == 0:
        print("Error: GCD is undefined for 0 and 0")
        return None

    # Base case
    if b == 0:
        return a

    # Recursive Euclidean algorithm
    return gcd(b, a % b)


# Test cases
print(gcd(54, 24))  # 6
print(gcd(48, 18))  # 6
print(gcd(101, 10))  # 1
