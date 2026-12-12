# Static attributes / Class attribute

class User:
    user_count = 0 # Class attribute
    
    def __init__(self, username, email): 
        self.username = username # instance attribute
        self.email = email # instance attribute
        User.user_count += 1 # User. instead of self. for being a class attribute... NOT an instance attribute
        
    def display_user(self):
        return (f"Username : {self.username}, Email : {self.email}")
        
user1 = User("superman", "sup@gmail.com")
user2 = User("batman", "bat@outlook.com")    

print(f"User 1 details... {user1.display_user()}")
print(f"User 2 details... {user2.display_user()}")
print(f"User count : {User.user_count}") # NOT self. remember!!
print(f"User1 count check... {user1.user_count}")
print(f"User2 count check... {user2.user_count}")
    
    

