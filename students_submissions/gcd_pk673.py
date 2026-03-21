def gcd(a: int, b: int) -> int:

    if (a==0 and b==0):
        print("error: gcd is undefined when both integers are zero")
        return None
    
    a,b = abs(a),abs(b)

    if (b==0):
        return a

    return gcd(b, a%b)

#tests

print(gcd(54, 24))   # Expected output: 6
print(gcd(48, 18))   # Expected output: 6
print(gcd(101, 10))  # Expected output: 1

print(gcd(17, 13))   # Expected output: 1 (primes)
print(gcd(-56, 42))  # Expected output: 14 (one negative num)
print(gcd(100, 50))  # Expected output: 50
print(gcd(13, 13))   # Expected output: 13 (same nums)
print(gcd(81, 27))   # Expected output: 27
print(gcd(0, 7))     # Expected output: 7 (one num is zero)
print(gcd(9, 0))     # Expected output: 9 (other num is zero)
print(gcd(-36, -24)) # Expected output: 12 (negative nums)
print(gcd(0, 0))     # Expected output: None (error should print)