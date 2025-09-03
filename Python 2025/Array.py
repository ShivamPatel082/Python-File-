import array as arr
import array
k =arr.array('i',[1,2,34,5,6])
#print(k)

# area of a triangle using python  ? 
a = arr.array('i', [1, 2, 3])
b = arr.array('d', [2.5, 3.2, 3.3])
# a.insert(len(a),4)
# a.append(4) #append insert number in last index of array
#insert number in last of index of ues length [len()]
a.insert(1,4)
# print(*a)
b.append(4.5)
# print(*b)
# print(a[1]) # Access element
# print(b[2])
 
# Remove element from array 
arr = array.array('i', [1, 2, 3, 1, 5])
print("The new created array is : ", end="")

for i in range(0, 5):
    print(arr[i], end=" ")

print("\r")
print("The popped element is : ", end="arr")
print(arr.pop(2))
print("The array after popping is : ", end="arr ")
for i in range(0, 4):
    print(arr[i], end=" ")

print("\r")
arr.remove(1)
print("The array after removing is : ", end="arr")
for i in range(0, 3):
    print(arr[i], end=" ")


# Count operator 
import array
my_array = array.array('i', [1, 2, 3, 4, 2, 5, 2])
count = my_array.count(2)
print("Number of occurrences of 2:", count)