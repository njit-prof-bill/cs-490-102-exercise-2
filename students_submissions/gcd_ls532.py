def gcd(a: int, b: int) -> int:
    if not isinstance(a, int) or not isinstance(b, int):
        print("GCD expects integer inputs")
        return None

    abs_a = abs(a)
    abs_b = abs(b)

    if abs_a == 0 and abs_b == 0:
        print("GCD is undefined as both numbers are zero")
        return None
    
    if abs_a == 0:
        return abs_b
    if abs_b == 0:
       return abs_a
    
    return gcd(abs_b, abs_a % abs_b)