import numpy as np

arr = np.array([1,2, 3])

finalarr = np.diff(arr)

print(finalarr)


arr2 = np.array([1, 2, 3, 4])

finalarr2 = np.diff(arr2, n = 2)
print(finalarr2)
