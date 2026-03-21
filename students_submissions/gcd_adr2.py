def gcd(a: int, b: int) -> int:

    a = abs(a)
    b = abs(b)

    if ( a == 0 ) and ( b == 0 ):
        print("Error: gcd(0,0) is undefined.")
        return None


    if ( b > a ):
        a, b = b, a

    if ( b == 0 ):
        return a
    else:
        return gcd( b, a%b ) 
