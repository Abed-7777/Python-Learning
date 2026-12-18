class Dog: 
    def __init__(self, name: str): 
        self.name = name 
    def __str__(self):
        return f"Dog: {self.name}"
d = Dog("Rex")
print(d) # Dog: Rex - not some < __main__.Dog object at 0x...>  
      