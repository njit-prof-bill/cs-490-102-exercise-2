def gcd(a: int, b: int) -> int:
    if a == 0 and b == 0:
        print("Error: GCD is undefined for a = 0 and b = 0")
        return None
    if b == 0:
        return abs(a)
    return gcd(b, a % b)

# Test cases
print(gcd(54, 24))  # Expected output: 6
print(gcd(48, 18))  # Expected output: 6
print(gcd(101, 10))  # Expected output: 1

print(gcd(3, 7)) # Expected output: 1
print(gcd(7, 3)) # Expected output: 1
print(gcd(20, 8)) # Expected output: 4
print(gcd(-20, 8)) # Expected output: 4
print(gcd(-15, -9)) # Expected output: 3
print(gcd(0, 5)) # Expected output: 5
print(gcd(0, 0)) # Expected output: None (error message)
