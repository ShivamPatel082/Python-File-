import numpy as np
arr = np.array([[1,2,3,4,5,6],[7,8,9,10,11,12]])

print('2nd element on 1st row: ', arr[0, 1])
print('5th element on 2nd row: ', arr[1, 4])
print('Last element on row: ', arr[1, -1])

# arr = np.array([[[1,2,3,4,5], [6,7,8,9,10]],[[11,12,13,14,15],[22,23,24,25,26]]])
# print(arr[0,1,3])