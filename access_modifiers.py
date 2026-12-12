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
        
    @property # getter property
    def email(self):
        print(f"Email accessed at {datetime.now()}")
        return self._email
        
user1 = User("superman", "sup@gmail.com", "123")
# user1.email = "this is not an email" # not good.
print(user1.email) # it looks like that we are accessing the protected email attribute directly but we are accessing the property... now this can be maintained according to necessity 
