# Ravel is faster than flatten() as it does not occupy any memory. 
# Return only reference/view of the original array
# Ravel is a library-level function. 
# If you modify the array you would notice that the value of the original array also changes.
import numpy as np
a = np.array([(1,2,3,4),(3,1,4,2)])
ra = np.ravel(a)
print ("\nFlatten array using ravel: ", ra)