# Accessing and Modifying Data:
# 1. Traditional approach (JAVA):
# make the data private and use getters and setters...

class User:
    def __init__(self, username, email, password):
        self.username = username
        self.__email = email # completely privated 
        self.password = password  
        
    def clean_email(self):
        return self.__email.lower().strip()
        
user1 = User("superman", " suP@Gmail.com", "123")

# The "Consenting Adults Philosophy" to POLICY... 

print(user1.clean_email())
print(user1.__email) # ERROR!! now it's IMPOSSIBLE to access the privated attribute outside the class 

# ACTUALLY... python does name mangling in order to protect the attribute.

# PROTECTED : _email (can be accessed outside the class)
# PRIVATE : __email (canNOT be accessed outside the class)