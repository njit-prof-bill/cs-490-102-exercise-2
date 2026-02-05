def gcd(a: int, b: int) -> int:

    if not isinstance(a, int) or not isinstance(b, int):
        print("Error: Both inputs must be integers.")
        return None

    if a == 0 and b == 0:
        print("Error: GCD is undefined when both numbers are zero.")
        return None

    a = abs(a)
    b = abs(b)

    if b == 0:
        return a

    return gcd(b, a % b)


print(gcd(54, 24))    
print(gcd(48, 18))   
print(gcd(101, 10))   
print(gcd(0,5))