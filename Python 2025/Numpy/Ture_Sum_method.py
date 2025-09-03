import numpy as np
data = np.array([10, 20, 30, 40, 50])
filtered_data = data[data > 25] # [30 40 50]
print(filtered_data)

'''
arr = np.array([True, False, True, True])
count = np.sum(arr)  
print(count)  # 3
'''
'''
arr = np.array([True, False, True, False], dtype=bool)
print(arr)  # [ True False  True False]
'''