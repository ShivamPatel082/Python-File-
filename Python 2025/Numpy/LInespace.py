# The linspace function in NumPy is used to create an array of evenly spaced values over a specified range.   
# It is particularly useful for generating a range of values for plotting or numerical analysis.
# The difference between linspace and arange is that linspace includes endpoints by default; arange does not
# The basic syntax of linspace is: 
# numpy.linspace(start, stop, num=50, endpoint=True, retstep=False, dtype=None, axis=0)
import numpy as np

arr = np.linspace(0, 10, 5 , dtype=int ,endpoint=True)
# The above code will create an array of 5 evenly spaced values between 0 and 10, inclusive.
print(arr)  

arr = np.linspace(5,50,10, dtype=int)
# The above code will create an array of 10 evenly spaced values between 5 and 50, inclusive.
print(arr)