def calculator(x,y,operation):
    try:
        if operation =='+':
            return x+y
        elif operation == '*':
            return x* y
        elif operation =='/':
            return x/y
        elif operation =='-':
            return x-y
        else:
            raise ValueError("Invalid Operation")
    except ZeroDivisionError:
        return "Cant Divided by Zero"
    except TypeError:
        return "Invalid Number"
    except ValueError:
        return str()
        
print(calculator(10,2,'+'))
print(calculator(10,2,''))
print(calculator(10,0))
print(calculator(10,"a"))
