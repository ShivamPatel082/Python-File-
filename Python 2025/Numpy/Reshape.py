# Reshape array in Numpy
# The reshape method in NumPy is used to change the shape of an array without changing its data.    
# The reshape method returns a new array with the same data but a different shape.
# The reshape method does not change the original array.
# The reshape method can be used to change the shape of an array to any shape as long as the total number of elements remains the same.
import numpy as np
arr =np.array([1,2,3,4,5,6])
# newarr = arr.reshape(2,3)
# print(newarr)
print(arr.reshape(2,3))