# -----------------Filter Array------------------ 
# A boolean index list is a list of booleans corresponding to indexes in the array.
# If the value at an index is True that element is contained in the filtered array, 
# if the value at that index is False that element is excluded from the filtered array.
# The boolean index list must be the same length as the array being filtered.

import numpy as np

arr = np.array([21,22,23,24,25])
x=[True,False,True,False,True]
filtered_array = arr[x] 
print("Filtered array using boolean index list: ", filtered_array)
'''
# The boolean index list can be created using a comparison operation.

a = np.array([21,22,23,24,25])
filtered_array = []
for i in a:
    if i > 23:
     filtered_array.append(True)
    else:
         filtered_array.append(False)
new = a[filtered_array]
print(filtered_array)
print(new)            '''