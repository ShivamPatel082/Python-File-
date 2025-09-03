#Random means something that can not be predicted logically.
# It is a process of generating numbers or symbols that are not predictable.
# Random numbers are used in various fields such as statistics, cryptography, and computer simulations.

from numpy import random

# Random generated integer number between 0 and 10
# x= random.randint(10) 
#print(x)

'''
#------------------ Random Integer ---------------------
x1= random.randint(10, size=2) # Random number between 0 and 10
x2= random.randint(10, size=(2, 3)) # Random number between 0 and 10
print(x1) 
print(x1.shape) # Shape of the array (2,)
print(x2)
print(x2.shape) # Shape of the array(2,3)
'''
'''
#------------------ Random Rand Float ---------------------
# Rand generated floating point number between 0 to 1
#x= random.rand()
x3= random.rand(2) # Random number between 0 and 1
x4 = random.rand(2, 3) # Random number between 0 and 1  
print(x3)   #(2=dimantion , 1=rows)
#print(x3.shape) # Shape of the array (2,)
print(x4)  #(2=dimantion , 3=rows)
print(x4.shape) # Shape of the array (2,3)
'''
'''
#------------------ Random Choice ---------------------'''
x5 = random.choice([1, 2, 3, 4, 5], size=(2, 3))                                                                                                             
print(x5) # Random number between 0 and 10

x6=random.choice([1, 2, 3, 4, 5])
print(x6) # Random number between 0 and 10