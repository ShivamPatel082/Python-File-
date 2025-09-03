# Creating shape of Array in Numpy
# The shape of an array in NumPy is a tuple that represents the size of each dimension of the array.
# The shape attribute of a NumPy array returns the dimensions of the array.
# The shape of an array can be changed using the reshape method.
# The reshape method returns a new array with the same data but a different shape.
# The reshape method does not change the original array.
import numpy as np
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.shape)

arr1 = np.array([1, 2, 3], ndmin=3)
print(arr1)
print(arr1.shape)
# The above code will create a 3D array with shape (1, 1, 3).