from numpy import random
import numpy as np
'''
# Shuffle an array randomly
arr = np.array([1, 2, 3, 4, 5])
random.shuffle(arr)
print(arr)  # The output will be a randomly shuffled version of the original array.
'''
#------------------ Permutation ---------------------
# The permutation function returns a permuted sequence or array.
# It does not modify the original array but returns a new one.
# The permutation() method returns a re-arranged array (and leaves the original array un-changed).
arr = np.array([1, 2, 3, 4, 5])
print (random.permutation(arr))