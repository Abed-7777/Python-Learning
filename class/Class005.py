class Counter: 
    def __init__(self):  
        self.count = 0
    def increment(self): 
        self.count += 1 
    def reset(self): 
        self.count = 5
c = Counter()
print(c.count)
               
c.increment()
print(c.count) 

c.reset()
print(c.count)
               
               