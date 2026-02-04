def findGCD(a: int, b: int) -> int:
  if a == 0:
    return b
  elif a < 0:
    print("Attempt to find the gcd of a negative number")
    return None
  return findGCD(b % a, a)

def main():
  print(findGCD(35, 15))
  print(findGCD(10, 15))
  print(findGCD(31, 2))
  print(findGCD(-6, 2))
  print(findGCD(0, 5))
  print(findGCD(54, 24))
  print(findGCD(48, 18)) 
  print(findGCD(101, 10))

if __name__ == "__main__":
  main()
