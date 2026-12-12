# Accessing and Modifying Data:

# 1. Traditional approach (JAVA):
# make the data private and use getter and setter methods...

# 2. getter and setter properties (modern and recommended approach)

from datetime import datetime
class User:
    def __init__(self, username, email, password):
        self.username = username 
        self._email = email # protected  
        self.password = password 
        
    @staticmethod # recommended   
    def validity(new_email): # remove/add self to use/unuse @decor
        valid_domains = [".com", ".in", ".edu"]
        if "@" in new_email and any(domain in new_email for domain in valid_domains):
            return True
        else : return False
        
    @property # getter 
    def email(self): # public email property
        print(f"Email accessed at {datetime.now()}")
        return self._email
    
    @email.setter # standard py way to create setter
    def email(self, new_email): # public email property
        if self.validity(new_email) == True:
            self._email = new_email
            print(f"Email changed at {datetime.now()}")
        else : 
            print("Not a valid email address")
            print(f"Email change DENIED at {datetime.now()}")

        
user1 = User("superman", "sup@gmail.com", "123") # the initial email needs to be validated too... else _email woulf bypass the validation criteria. 
print(f"Email before change {user1.email}")
user1.email = "bat@outlook.in" 
print(f"Email after change {user1.email}")
 # now we can use email as an attribute even though it's a function... thanks to decorator :)


