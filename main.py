import random
from itertools import count, islice
from sys import getsizeof
from typing import Iterator, Iterable, Callable

def printIterable(iterable: Iterable[int]) : 
    for num in iterable:
        print(num)
class NumbersStream:
    def __init__(self, start: int = 0):
        self.start = start
    def __iter__(self) -> Iterator[int]:
        for num in  count(self.start):
            yield(num) 
    def limit(self, lim: int)->Iterable[int] :
        return islice(self, lim)       

class RandomNumbersStream:
    def __init__(self, min: int = -10 ** 20, max: int = 10 ** 20):
        self.min = min
        self.max = max
        self.predicate: Callable[[int], bool] = None
        self.limit_value = None
        self.distinct = False
    
    def setFilter(self, predicate):
        self.predicate = predicate

    def setLimit(self, limit: int):
        self.limit_value = limit

    def setDistinct(self):
        self.distinct = True
    
    def resetDistinct(self):
        self.distinct = False

    def __iter__(self) -> Iterator[int]:
        generated = set()
        count = 0
        
        while self.limit_value is None or count < self.limit_value:
            num = random.randint(self.min, self.max)
            
            if (self.distinct and num in generated) or (self.predicate and not self.predicate(num)):
                continue
            self.distinct and generated.add(num)
            
            yield num
            count += 1
            
            if self.limit_value is None and count >= 1000: 
                break

stream = NumbersStream(10) 
stream1 = stream.limit(200)
stream2 = stream.limit(200)
filteredList = [num for num in stream1 if num % 2] 
filteredGenerator = (n for n in stream2 if n % 2)
for x in filteredGenerator:
    print(x)
print(f"size of generator object is {getsizeof(filteredGenerator)}; sizeof list object is {getsizeof(filteredList)}") 

if __name__ == "__main__":
    print("\nEndless Random Numbers (break after 5):\n")
    numbers = RandomNumbersStream(min=10, max=100)
    count = 0
    for num in numbers:
        print(num)
        count += 1
        if count >= 5:
            break
    
    print("\nEndless Even Random Numbers (break after 5):\n")
    numbers2 = RandomNumbersStream(min=10, max=100)
    numbers2.setFilter(lambda n: n % 2 == 0)
    count = 0
    for num in numbers2:
        print(num)
        count += 1
        if count >= 5:
            break

    print("\nLimited even random numbers:\n")
    numbers3 = RandomNumbersStream(min=10, max=100)
    numbers3.setFilter(lambda n: n % 2 == 0)
    numbers3.setLimit(10)
    printIterable(numbers3)
    
    print("\nSport Lotto:\n")
    numbers4 = RandomNumbersStream(min=1, max=50)
    numbers4.setDistinct()
    numbers4.setLimit(10)
    printIterable(numbers4)