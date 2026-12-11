class Person:
    def __init__(self, name, age):
        self.name = name # attribute
        self.age = age # attribute
        
    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.") # personalization
        
p1 = Person("Mainak", 20) # Instantiation
print(p1.name) 
print(p1.age)
p1.greet()

p2 = Person("Sayak", 21) # Instantiation
print(p2.name)
print(p2.age)
p2.greet()