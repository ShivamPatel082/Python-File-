# numbers = [1, 2, 3, 4, 5]
# squares = []
# for num in numbers:
#     squares.append(num ** 2)

num = [1,2,3,4,5]
# newlist = [x for x in fruits if "a" in x]
squres = [n ** 2 for n in num]
# print(squres)

evens = [x for x in range(1, 21) if x % 2 == 0]
# print(evens)

b = "Hello, World!"
print(b[::2])