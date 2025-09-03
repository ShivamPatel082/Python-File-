# class Subject:

#     def __init__(self, attr1, attr2):
#         self.attr1 = attr1
#         self.attr2 = attr2


# obj = Subject('Maths', 'Science')
# print(obj.attr2)
# print(obj.attr1)  

# class Car():
    
#     # init method or constructor
#     def __init__(self, model, color):
#         self.model = model
#         self.color = color
        
#     def show(self):
#         print("Model is", self.model )
#         print("color is", self.color )
        
# # both objects have different self which contain their attributes
# audi = Car("audi a4", "blue")
# ferrari = Car("ferrari 488", "green")

# audi.show()     # same output as car.show(audi)
# ferrari.show()  # same output as car.show(ferrari)

# print("Model for audi is ",audi.model)
# print("Colour for ferrari is ",ferrari.color)

# class Animal:
#     def __init__(self, name):
      
#       	# Storing the name of the animal
#         self.name = name  

#     def sound(self):
      
#         # This method should be implemented by subclasses
#         raise NotImplementedError("Subclasses must implement this method")

# class Dog(Animal):
#     def sound(self):
      
#         # Dog-specific sound
#         return "Woof!"

# # Creating instances
# # Animal instance with generic name
# a = Animal("Generic Animal")  

# # Dog instance with name 'Buddy'
# d = Dog("Buddy")  

# # Accessing attributes and methods
# print(a.name)  # Output: Generic Animal
# print(d.name)    # Output: Buddy
# print(d.sound())  # Output: Woof!
# ------------------------------------
# marks=[]
# f1 =int(input("Enter Marks: "))
# marks.append(f1)
# f2 =int(input("Enter Marks: "))
# marks.append(f2)
# f3 =int(input("Enter Marks: "))
# marks.append(f3)
# f4 =int(input("Enter Marks: "))
# marks.append(f4)
# f5 =int(input("Enter Marks: "))
# marks.append(f5)
# marks.sort()
# print(marks)
# --------------/--------------
# l =[1,23,4,5,6]
# print(sum(l))
# --\-\-\\\-\-\\---------------
info ={12,23,4,'shivam'}
for item in info:
    print(item)