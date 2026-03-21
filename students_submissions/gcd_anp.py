def gcd(a:int, b:int)->int:
    
    a=abs(a)
    b=abs(b)
    
    if a==0 and b==0:
        print("gcd(0,0) is undefined")
        return 0
    
    #base case
    if b==0:
        return a
    return gcd(b, a%b)

#some test cases
print(gcd(60, 18))
print(gcd(13, 17))
print(gcd(-24, -36))
print(gcd(0, 0))
    