def gcd(a: int, b: int) -> int:

    num1 = abs(a)
    num2 = abs(b)

    #if both numbers are 0, return 0
    if num2 == 0:
        return num1
    r = num1%num2

    if r ==0:
        return num2
    else:
        return gcd(num2,r)



print(gcd(462, 1071))
print(gcd(48, 56))
print(gcd(-48, 18))
print(gcd(0, 10))
print(gcd(0, 0))
print(gcd(101, 103))
print(gcd(1000, 1))
print(gcd(75, 75))
print(gcd(-15, -25))
print(gcd(10, 0))