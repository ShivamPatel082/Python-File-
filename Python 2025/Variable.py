def f():
    
    # local variable
    print("Inside Function:",s)

# Driver code
s = "I love Geeksforgeeks"
# f()
# print(s)

# This function uses global variable s
def f():
    print("Inside Function", s)


# Global scope
s = "I love Geeksforgeeks"
s += 'GFG'
f()
print(s)