# Accessing and Modifying Data:
# 1. Traditional approach (JAVA):
# make the data private and use getters and setters...

class User:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email # attribute protected... can't read this attribute outside this class or through subclasses
        self.password = password  
        
    def clean_email(self):
        return self._email.lower().strip()
        
user1 = User("superman", " suP@Gmail.com", "123")
print(user1._email) # protected attributes should not be accessed for best practise although in py they are accessable. [((IMPORTANT))]
print(user1.clean_email())

user1._email = "hehehe"
print(user1._email)