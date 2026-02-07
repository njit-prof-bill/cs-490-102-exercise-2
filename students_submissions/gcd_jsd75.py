def gcd(a: int, b: int) -> int:
    if type(a) is not int or type(b) is not int:
        print("This function only accepts integers.")
        return None

    if a == 0 and b == 0:
        print("gcd(0, 0) is undefined")
        return None

    a, b = abs(a), abs(b)

    if b == 0:
        return a

    return gcd(b, a % b)

# Test cases
print(gcd(54, 24))    # 6
print(gcd(48, 18))    # 6
print(gcd(12, 20))    # 4
print(gcd(101, 10))   # 1
print(gcd(7, 13))     # 1

print(gcd(0, 5))      # 5
print(gcd(5, 0))      # 5
print(gcd(-12, 20))   # 4
print(gcd(-8, -12))   # 4
print(gcd(1, 1))      # 1
print(gcd(0, 0))      #error 
print(gcd(3.5, 2))    #error
print(gcd("4", 2))    #error
