# Function to check if a number is even
def even(n):
    return n % 2 == 0

a = [1, 2, 3, 4, 5, 6]
b = filter(even, a)

# Convert filter object to a list
# print(list(b))

a = [1, 2, 3, 4, 5, 6]
b= filter(lambda x: x%2==0,a)
# print(list(b))
c = map(lambda x: x*2,b)
print(list(c))
