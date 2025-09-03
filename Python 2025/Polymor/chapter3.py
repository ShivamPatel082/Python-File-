def square(x):
    return x ** 2

def cube(x):
    return x ** 3

def apply_operation(func, numbers):
    return [func(num) for num in numbers]

# Polymorphism in action
numbers = [1, 2, 3, 4]
print(apply_operation(square, numbers))  
print(apply_operation(cube, numbers))   