# Simple way to Iter Number
Num = iter([1,2,3,4,5])
for number in Num:
    print(number)
    
'''class Counter:
    def __init__(self):
        self.num = 1

    def __iter__(self):
        return self  # The iterator object itself

    def __next__(self):
        if self.num  > 5:
            raise StopIteration  # Stop when 5 is exceeded
        value = self.num
        self.num += 1
        
        return value

count = Counter()
for num in count:
    print(num)  
'''
'''
class SimpleIterator:
    def __init__(self):
        self.current = 1
        self.end = 5

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.end:
            raise StopIteration
        else:
            self.current += 1
            return self.current - 1
            # return self.current - 1

# Using the iterator
iterator = SimpleIterator()
for number in iterator:
    print(number)
    '''
    # Using Getitem Function
class SimpIter:
    def __getitem__(self,index):
        if index < 5:
            return index + 1
        raise IndexError
nums = SimpIter()
for num in nums:
    print(num)
    
'''
# Using Itertools Function
import itertools

# Create an iterator that counts from 1 to 5
numbers = itertools.islice(itertools.count(1), 5)

# Using the iterator
for number in numbers:
    print(number)
'''
