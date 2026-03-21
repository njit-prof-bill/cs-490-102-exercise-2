def gcd(a: int, b: int) -> int:

    if a == 0 and b == 0:
        print("a == 0 and b == 0")
        return
    
    if a or b < 0:
        a = abs(a)
        b = abs(b)

    if b == 0:
        return a
    
    return gcd(b, a % b)

# Test cases
print(gcd(54, 24))  # Expected output: 24
print(gcd(48, 18))  # Expected output: 18
print(gcd(101, 10))  # Expected output: 10     
print(gcd(1,-1))    # Expected output: 1
print(gcd(1992343,234234))  # Expected output: 1
print(gcd(-1324, 932))  # Expected output: 4
print(gcd(0,0)) # Expected outptu: a == 0 and b == 0, None.
print(gcd(-1, 0)) # Expected output: 1