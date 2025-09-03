# Flattening array means converting a multidimensional array in 1-D Array
# Ravel is faster then Flattening array

import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6]])

# newarr = arr.reshape(-1)

print(arr.reshape(-1))