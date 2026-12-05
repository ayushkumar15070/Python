import numpy as np

arr = np.array([1, 2, 3])
print(arr)


arr2 = np.array([1, 2, 1, 1, 1, 12, 3, 4, 5, 6])

finalarr2 = np.unique(arr2)
print(finalarr2)


arr3 = np.array([1, 2, 3, 4, 5])
arr4 = np.array([2, 3, 4, 5, 6])

finalarr3 = np.union1d(arr3, arr4)
print(finalarr3)


arr5 = np.array([1, 2, 3, 4])
arr6 = np.array([2, 3, 5, 6])

finalarr4 = np.intersect1d(arr5, arr6, assume_unique=True)

print(finalarr4)