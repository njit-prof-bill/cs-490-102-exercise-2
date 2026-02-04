def gcd(a: int, b: int) -> int:
  if a == 0:
    return b
  elif a < 0:
    print("Attempt to find the gcd of a negative number")
    return None
  return findGCD(b % a, a)

def main():
  print(gcd(35, 15))
  print(gcd(10, 15))
  print(gcd(31, 2))
  print(gcd(-6, 2))
  print(gcd(0, 5))
  print(gcd(54, 24))
  print(gcd(48, 18)) 
  print(gcd(101, 10))

if __name__ == "__main__":
  main()
