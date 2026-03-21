def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the recursive Euclidean algorithm.
    Handles edge cases including negative numbers, zero, and invalid inputs.
    """
    # Validate inputs
    if not isinstance(a, int) or not isinstance(b, int):
        print("Error: Both arguments must be integers.")
        return None
    
    # Handle cases where both numbers are zero
    if a == 0 and b == 0:
        print("Error: GCD is undefined when both numbers are zero.")
        return None
    
    # Convert to absolute values for calculation
    a = abs(a)
    b = abs(b)
    
    # Base case: if b is 0, return a
    if b == 0:
        return a
    
    # Recursive case: apply Euclidean algorithm
    return gcd(b, a % b)