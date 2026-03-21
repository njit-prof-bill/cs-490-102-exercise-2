def gcd(a: int, b: int) -> int:
    try:
        a, b = abs(a), abs(b)
        if a < b:
            raise Exception
        r = a % b

    except ZeroDivisionError:
        print('ERROR: Cannot divide by zero.')
        return None
    
    except TypeError:
        print('ERROR: One or more of the inputs are of an invalid type.')
        return None

    except Exception:
        print(f'ERROR: {a} is not greater than {b}')
        return None

    if r == 0:
        return b
    
    return gcd(b, r)
