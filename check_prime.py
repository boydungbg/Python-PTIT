import math
input_test = input()

number_test = int(input_test)
if number_test > 10:
  exit()

def gcd(a, b):
  while b != 0:
    n = a
    a = b
    b = n % b
  return a

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True 
  
for _ in range(number_test):
  n = int(input())
  if (1 >= n >= 10000):
    exit()
  number_of_k = 0
  for k in range(1, n):
    if gcd(k,n) == 1:
      number_of_k = number_of_k + 1
  if is_prime(number_of_k):
    print("YES")
  else:
    print("NO")
  