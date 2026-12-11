# Accessing and Modifying Data:
# 1. Traditional approach (JAVA):
# make the data private and use getters and setters...

class User:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email # protected... shouldn't read modify the variable attribute data outside the class
        self.password = password  
        
    def get_email(self):
        return self._email
        
user1 = User("superman", "sup@gmail.com", "123")

# The "Consenting Adults Philosophy" to POLICY... but PROTECTED attribute is recommended for flexibility...

# Q. How do we read if need arises?
# A. Using getters and setters

print(user1.get_email()) # getter to read protected attribute data

