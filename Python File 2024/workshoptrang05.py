n=int(input("Enter the number: "))
for i in range(n):
     print(" "*(n-i)+" *"*(i+1))
for j in range(n-1):  
     print(" "*(j+2)+" *"*(n-1-j))
