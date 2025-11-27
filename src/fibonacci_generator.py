def fibonacci_generator(n=None):
    a, b = 0, 1
    count = 0
    
    while n is None or count < n:
        yield a
        a, b = b, a + b
        count += 1

def fibonacci_list(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    fib_sequence = [0, 1]
    for i in range(2, n):
        fib_sequence.append(fib_sequence[i-1] + fib_sequence[i-2])
    
    return fib_sequence[:n]

def is_fibonacci_number(num):
    if num < 0:
        return False
    
    a, b = 0, 1
    while a <= num:
        if a == num:
            return True
        a, b = b, a + b
    return False

class Fibonacci:
    def __init__(self, max_value=None, max_count=None):
        self.max_value = max_value
        self.max_count = max_count
    
    def __iter__(self):
        self.a = 0
        self.b = 1
        self.count = 0
        return self
    
    def __next__(self):
        if self.max_count and self.count >= self.max_count:
            raise StopIteration
        
        if self.max_value and self.a > self.max_value:
            raise StopIteration
        
        current = self.a
        self.a, self.b = self.b, self.a + self.b
        self.count += 1
        return current