import numpy as np

num1 = 4
num2 = 5

result = np.lcm(num1, num2)
print(result)


arr = np.array([1, 2, 3])

finalarr = np.lcm.reduce(arr)
print(finalarr)


arr2 = np.arange(1, 11)

finalarr2 = np.lcm.reduce(arr2)

print(finalarr2)