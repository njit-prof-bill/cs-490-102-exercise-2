#function for calculating GCD
def gcd(a: int, b: int) -> int:
	
	#check valid input/edge cases
	if not isinstance(a, int) or not isinstance(b, int):
		print("Error: please type two integers.")
		return None
	
	if a == 0 and b == 0:
        	print("Error: GCD undefined for a=0 and b=0.")
        	return None
	
	#Ensures values provided are non-negative
	a, b = abs(a), abs(b)

	#base case
	if b == 0:
		return a

	#recursive euclidean algorithm
	return gcd(b, a % b)

#test cases
#print(gcd(54, 24)) 
#print(gcd(48, 18))
#print(gcd(101, 10))
	

