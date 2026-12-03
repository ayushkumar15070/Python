import numpy as np


arr = np.array([1, 2, 3])
arr2 = np.array([2, 3, 4])

finalarr = np.add(arr, arr2)
print(finalarr)

finalarr2 = np.sum([arr, arr2])
print(finalarr2)


arr3 = np.array([2, 3, 4])
arr4 = np.array([5, 6, 6])

finalarr3 = np.sum([arr3, arr4], axis = 1)
print(finalarr3)


arr5 = np.array([1, 2, 3])
finalarr4 = np.cumsum(arr5)
print(arr4)

