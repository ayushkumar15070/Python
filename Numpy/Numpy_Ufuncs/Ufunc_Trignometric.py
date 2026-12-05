import numpy as np

arr = np.array([1, 2, 3])
print(arr)



x = np.sin((np.pi)*3/2)
print(x)

arr2 = np.array([np.pi/1, np.pi/2, np.pi/3, np.pi/4])

finalarr = np.sin(arr2)
print(finalarr)


arr3 = np.array([90, 180, 270, 360])

finalarr2 = np.deg2rad(arr3)
print(finalarr2)


arr4 = np.array([np.pi/2, np.pi/3, np.pi, np.pi*3])

finalarr3 = np.rad2deg(arr4)
print(finalarr3)


