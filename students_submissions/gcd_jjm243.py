def gcd(a: int, b: int): -> int:


if not Isinstance(a, int) or not Isinstance(b, int):
   print("Error: Input must be integers. ")
   return none

if a == 0 and b == 0:
   print("Error: GCD is undefined when both inputs are zero, ")
   return none

a, b = abs(a), abs(b)

if b ==0:
   return a


return gcd(b, a % b)


print (gcd(24, 28))
print (gcd(32, 16))
print (gcd(81, 20))
print (gcd(-20, 18))
print (gcd(0, 5))
print (gcd(0, 0))
print (gcd(7, 13))
