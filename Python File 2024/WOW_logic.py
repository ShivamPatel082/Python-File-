# import math 
# # print(int(math.sqrt(ord('\x19'))))
# # print(sum([True,True,True,True,True]))
# print   (len("abcde"))
# print(~False)
# a='2'
# b='2'
# print(a is b)
# ------------------
# print(f"Welcome, {input ('Enter your name')}")
# name = input("Enter ur name ")
# print("hello", name, "welcome to the desk ")

# ps = "1234pas"
# mark ="*" * len(ps)
# print(mark)
# num = int(input("Enter number "))
# print("Even" if sum(map(int,  str(num)))% 2 ==0 else "odd") 
# print(2 * "python")
# print(bool(" "))
# print(sum([1,2,3]))
# from math import  pi
# print(f"{pi:1f}")

class WOW_logic:
    def checkStatus( self, a, b, flag):
        # code here
        if ((a> 0 and b<0) and flag == False):
            return True
            
        if ((a<0 and b>0 )and flag == False):
            return True
        
        if (a<0 and b<0 and flag == False):
            return True
        
        return False
    #  -------------------------------------------   
print("a" * True + "b" * False )