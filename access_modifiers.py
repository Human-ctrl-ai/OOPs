# Accessing and Modifying Data:

# 1. Traditional approach (JAVA):
# make the data private and use getters and setters...

# 2. Properties (modern and recommended approach)

class User:
    def __init__(self, username, email, password):
        self.username = username 
        self.email = email # not protected/privated  
        self.password = password 
        
user1 = User("superman", "sup@gmail.com", "123")
user1.email = "this is not an email" # not good.
print(user1.email)
