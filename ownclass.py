class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
    
    def bark(self):
        print("whoof whoof")
        
dog1 = Dog("Bruce", "Huskie") # instance-of-Dog-Class
dog1.bark()
print(dog1.name)
print(dog1.breed)
 
dog2 = Dog("Freya", "GreyHound") 
dog2.bark()
print(dog1.name)
print(dog1.breed)