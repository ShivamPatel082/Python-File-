from array import *

def show(arr):
	for i in arr:
		print(i, end=', ')

arr = array('i', [16, 27, 77, 71, 70,
				75, 48, 19, 110])
show(arr)
#---------------------
from array import *

def Product(arr):
	p = 1
	for i in arr:
		p *= i
	print("Product: ", p)

arr = array('f', [4.1, 5.2, 6.3])
Product(arr)
#------------------

def print_animals(animals):
	for a in animals:
		print(a)

# Created a list of type string
animals = ["Cat", "Dog", "Tiger", 
		"Giraffe", "Wolf"] 

# passing the entire list as a parameter
print(animals) 
#------------------------
def Product(nums):
	p = 1
	for i in nums:
		
		# Multiplication of every element 
		# of nums with each other
		p *= i 
	print("Product: ", p)

# Created a list of integers
nums = [4, 5, 6] 

# Passed the entire list as a parameter
Product(nums) 
