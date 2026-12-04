import numpy as np

num1 = 5
num2 = 7

result = np.gcd(num1, num2)
print(result)

arr = np.array([1, 2, 3])

finalarr = np.gcd.reduce(arr)
print(finalarr)