#       List Access Element 
fruit=['Apple','Banana','Grapes','Guava']
try:
    index = int(input("Enter an index(0-3):"))
    print(fruit[index])
except ValueError:
    print("Enter Valid int! ")
except IndexError:
    print("Index Out of Box")