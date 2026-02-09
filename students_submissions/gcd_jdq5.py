def gcd(a: int, b:int)->int:
    if b == 0:
        return a
    arg2 = a%b

    factor = gcd(b, arg2)
    return factor

print(gcd(54, 24))
print(gcd(48, 18))
print(gcd(101, 10))
