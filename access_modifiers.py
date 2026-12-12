# Accessing and Modifying Data:
# 1. Traditional approach (JAVA):
# make the data private and use getters and setters...

from datetime import datetime
class User:
    def __init__(self, username, email, password):
        self.username = username # can be checked if the username is already taken
        self._email = email # can be checked if the email is already taken
        self.password = password # can be checked if the password is valid according to the organization's policy
        
    def get_email(self):
        print(f"Email accessed at {datetime.now()}")
        return self._email
    
    def set_email(self, new_email): # one time validation, code modularity maintained.
        valid_domains = (".com", ".in", ".edu")
        if "@" in new_email and any(domain in new_email for domain in valid_domains):
            print(f"Email changed at {datetime.now()}")
            self._email = new_email
        else: print("Invalid Email address entered...")
        
user1 = User("superman", "sup@gmail.com", "123")

print("before update...")
print(user1.get_email()) 

print("after update...")
user1.set_email("bat@outlook.hehe") 
