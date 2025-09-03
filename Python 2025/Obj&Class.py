# class Dog:
#     species = "Canine"  # Class attribute

#     def __init__(self, name, age):
#         self.name = name  # Instance attribute
#         self.age = age  # Instance attribute

# # Creating an object of the Dog class
# dog1 = Dog("Buddy", 3)

# # print(dog1.name) 
# # print(dog1.species)
# # print(dog1.age)
# # # ----------------------------

# class Dog:
#     def bark(self):
#         print(self.name)

# dog1 = Dog("bunny",3)
# dog1.bark()

# Python program to demonstrate instantiating
# a class
class Dog:

	# A simple class attribute
	attr1 = "mamal"
	attr2 = "dog"

	# A sample method
	def fun(self):
		print("I'm a", self.attr1)
		print("I'm a", self.attr2)
		
	def greet(self):
            print("hope you are doing well")


# Driver code
# Object instantiation
Rodger = Dog()

# Accessing class attributes and method through objects
print(Rodger.attr1)
print(Rodger.attr2)
Rodger.fun()
Rodger.greet()
      