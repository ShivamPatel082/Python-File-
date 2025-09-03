a = [ ]
a.append(17 )
print(a)
a.insert(0,3)
print(a)
a.extend([12,14,11,5])
print(a)
#----------------------------------------------
b = [10, 20, 30, 40, 50] # Add Element in list 
b [1]=23
print(b)

b.remove(10)
print(b)

pop_val = b.pop(3)
print(pop_val)
print("After pop Value ", b)

del b[1]
print("B",b)

c =['Ant', 'Ball', 'Cat']
for item in c:
    print(item)
#-------------------------------------------------
#   Nested Lists and Multidimensional Lists
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
# print(matrix[1][1])


length = len(b)
# print(length)

count =0
for  val in  b:
    count +=1
    print("this count ",count)

d = [10, 230, 30, 440, 50] # Add Element in list 
d[1], d[4] = d[4], d[1]
# print(d)

tem =d[1]
d[1] = d[3]
d[3] = tem
print(d)

# -----------------------
x= [1,2,3,4,3,5,6,3,5,6,8,9,2]
x=list(set(x))
print(x)

x.reverse()
print(x)

s = [12,33,55,6,8,2]
if 33 in s:
    print("is exists")
else:
    ("is not exist")
#   Tupel and Set are similer action work
#   Dictionaries in Python ---------------
#   (Key: 'Value') keys can’t be repeated and must be immutable. which makes it easier to find values.
e={1:'shivam', 2:'patel', 3:'BCA'}
print(e)