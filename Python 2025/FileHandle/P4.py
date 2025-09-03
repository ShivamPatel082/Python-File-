#Division with Error Handling
def divide_number(a,b):
    try:
        result= a/b
        print(f"the Resulr is {result}")
    except ZeroDivisionError:
        print("Error404 : Can't divided by zero!")
divide_number(10,2)
divide_number(10,0)