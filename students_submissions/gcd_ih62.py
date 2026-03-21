def gcd(a: int, b: int) -> int:
    if not isinstance(a, int) or not isinstance(b, int):
        print("Error: inputs should be integers.")
        return None

    if a == 0 and b == 0:
        print("Error: numbers are 0 and 0.")
        return None

    a, b = abs(a), abs(b)
    return a if b == 0 else gcd(b, a % b)

# Test cases
print(gcd(54, 24)) 
print(gcd(48, 18)) 
print(gcd(101, 10))


