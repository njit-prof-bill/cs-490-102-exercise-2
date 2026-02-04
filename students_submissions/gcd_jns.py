# Function expects input of two integers, will recurse through modulus until GCD is found
def gcd(a: int, b: int) -> int:
    if (type(a) is not int) or (type(b) is not int):
        return "This function is only meant to handle integer parameters!"
    if a == 0:
        return b
    else:
        return gcd(b%a,b) # if a reminder is left from modulus operation, gcd is still not found
    
# modulus function will handle negative numbers
# division by zero error is handled by recursion break statement
# prime numbers will have GCD of 1
# check condition will verify that a and b are integers

# Test cases
print(gcd(12, 20))  # Expected output: 4
print(gcd(-12, 20))  # Expected output: -4
print(gcd(12,0)) # Expected output: 0
print(gcd(41,7)) # Expected output: 1
print(gcd(1.1,2)) # Check error case

# Code Reference #
# https://www.geeksforgeeks.org/dsa/euclidean-algorithms-basic-and-extended/ #