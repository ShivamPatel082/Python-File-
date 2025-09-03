celsius= [0, 20, 37, 100]
fr=map(lambda c : (c*9/5)+32,celsius)
print(list(fr))

a = [1, 2, 3]
b = [4, 5, 6]
res = map(lambda x, y: x + y, a, b)
print(list(res))

# Using custom function in "function" parameter
# This function is simply doubles the provided number
a = [1, 2, 3, 4]
def double(val):
  return val*2

res = list(map(double, a))
print(res)