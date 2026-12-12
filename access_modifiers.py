# Accessing and Modifying Data:
# 1. Traditional approach (JAVA):
# make the data private and use getters and setters...

from datetime import datetime
class User:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email # protected... shouldn't read modify the variable attribute data outside the class
        self.password = password  
        
    def get_email(self):
        print(f"Email accessed at {datetime.now()}")
        return self._email
    
    def set_email(self, new_email):
        valid_domains = (".com", ".in", ".edu")
        if "@" in new_email and any(domain in new_email for domain in valid_domains):
            print(f"Email changed at {datetime.now()}")
            self._email = new_email
        else: print("Invalid Email address entered...")
        
user1 = User("superman", "sup@gmail.com", "123")

# The "Consenting Adults Philosophy" to POLICY... but PROTECTED attribute is recommended for flexibility...

# Q. How do we read if need arises?
# A. Using getters and setters

print("before update...")
print(user1.get_email()) # getter to read protected attribute data

# user1._email = "1234567890" # NO!... it's protected

print("after update...")
user1.set_email("bat@outlook.hehe")
print(user1.get_email())

# BUT WHY?? to keep track of every operation... Eg : checking the date and time when the function is being use to read or change the data...
