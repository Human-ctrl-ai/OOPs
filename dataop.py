class User:
    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.password = password
        
    def say_hi_to_user(self, user): # specific to each
        print(f"Sending message to {user.username}: Hi {user.username}, it's {self.username}")   
        
user1 = User("superman", "sup@gmail.com", "123")
# user2 = User("batman", "bat@outlook.com", "abc")
        
# # user 1 want's to say hi to user 2

# user1.say_hi_to_user(user2)

print(user1.email)
user1.email = "hehehe" # invalid format
print(user1.email)