def gcd(a: int, b: int) -> int:
    if isinstance(a, bool) or isinstance(b, bool):
        print("Error: gcd(a, b) expects integers, not booleans.")
        return None

    if not isinstance(a, int) or not isinstance(b, int):
        print(f"Error: gcd(a, b) expects integers. Got types: {type(a).__name__}, {type(b).__name__}.")
        return None

    if a == 0 and b == 0:
        print("Error: gcd(0, 0) is undefined.")
        return None

    a, b = abs(a), abs(b)

    if b == 0:
        return a

    return gcd(b, a % b)

print(gcd(54,24))
print(gcd(48,18))
print(gcd(101,10))
