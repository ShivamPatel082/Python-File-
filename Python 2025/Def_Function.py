def apply_function(func, arg):
    return func(arg)
def square(x):
    return x ** 2
result = apply_function(square, 5)
print(result)
#----------------------------

class python_def_keyword:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def say_hello(self):
        print(f"Hello, my name is {self.name} " +
              f"and I am {self.age} years.")
python_def_keyword1 = python_def_keyword("Shivam", 24)
python_def_keyword1.say_hello()

# Python program to illustrate functions 
# can be passed as arguments to other functions 
def shout(text): 
	return text.upper() 

def whisper(text): 
	return text.lower() 

def greet(func): 
	# storing the function in a variable 
	greeting = func("""Hi, I am created by a function passed as an argument.""") 
	print (greeting) 

greet(shout) 
greet(whisper) 
#---------- Method ---------------------
import math
ceil_val= math.ceil(12.45)
print("ceil_val of 12.45 is ", ceil_val) 

#Function 
s = sum([12,1,3])
print(s)
mx = max([12,22,656,90])
print(mx)

#--------- First Class Function -----------
# Python program to illustrate functions 
# can be treated as objects 
def shout(text): 
	return text.upper() 

print (shout('Hello')) 
yell = shout 
print (yell('Hello')) 
