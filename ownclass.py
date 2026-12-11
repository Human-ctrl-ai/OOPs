class Dog:
    def __init__(self, name, breed, owner): # self is mainly used to maintain object's individuality... used to access the specific object's attributes inside the class...
        self.name = name
        self.breed = breed
        self.owner = owner # the owner class attributes would be passed here
    
    def bark(self): # same for all objects
        print("whoof whoof")
        
class Owner:
    def __init__(self, name, address, contact_no):
        self.name = name
        self.location = address # var and para name can be different
        self.ph_no = contact_no # var and para name can be different
    
owner1 = Owner("Sayak", "INDIA", "0123456789") # In Python 3, integer literals cannot start with a leading 0 (except 0 itself or base prefixes like 0o, 0x, 0b). Writing 0123456789 triggers a SyntaxError: leading zeros in decimal integer literals are not permitted. How to fix it... Store phone numbers as strings instead of integers: 
      
dog1 = Dog("Bruce", "Huskie", owner1) # instance-of-Dog-Class
# dog1.bark()
# print(dog1.name)
# print(dog1.breed)
# print(dog1.owner) # would return only the memory location... not the actual values...
print(dog1.owner.name)

owner2 = Owner("Mainak", "Singapore", "0000000000") # different from dog1
 
dog2 = Dog("Freya", "GreyHound", owner2) 
# dog2.bark()
# print(dog2.name)
# print(dog2.breed)
print(dog2.owner.name)
