import numpy as np

arr = np.array([1, 2, 3, 4])

finalarr = np.prod(arr)

print(finalarr)


arr2 = np.array([1, 2, 3, 4])
arr3 = np.array([5, 6, 7, 8])

finalarr2 = np.prod([arr2, arr3])
print(finalarr2)


arr4 = np.array([1, 2, 3, 4])
arr5 = np.array([5, 6, 7, 8])

finalarr3 = np.prod([arr4, arr5], axis = 1)

print(finalarr3)


arr6 = np.array([1, 2, 3, 4])
arr7 = np.array([5, 6, 7, 8])

finalarr4 = np.cumprod([arr6, arr7])
print(finalarr4)


