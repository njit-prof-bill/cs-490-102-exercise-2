def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the Euclidean algorithm.
    """
    # Implement your solution here

    # make sure a and b are ints
    if not isinstance(a, int) or not isinstance(b, int):
        print("error: a and b must be ints")

        return None

    # gcd of 0 and 0 is undefined
    if a == 0 and b == 0:
        print("error: gcd of 0 and 0 is undefined")
        return None

    # convert to absolute values
    a = abs(a)
    b = abs(b)

    # base case; gct of a number and 0 is the number
    if b == 0:
        return a

    # recursive case: run a % b until b == 0
    return gcd(b, a % b)

# test cases
print(gcd(54, 24))     # output: 6
print(gcd(48, 18))     # output: 6
print(gcd(101, 10))    # output: 1
print(gcd(-54, 24))    # output: 6
print(gcd(0, 5))       # output: 5
print(gcd(0, 0))       # output: error (gcd(0,0) is undefined)
print(gcd(7, 13))      # output: 1
print(gcd(3.5, 2))     # output: error (must be int)
