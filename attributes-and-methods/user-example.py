# Static attributes

class User:
    user_count = 0  # Static attribute to count number of users

    def __init__(self, username, email):
        self.username = username
        self.email = email
        User.user_count += 1

    def display_user(self):
        print(f"Username: {self.username}, Email: {self.email}")


user1 = User("alice", "alice@gmail.com")
user2 = User("bob", "bob@outlook.com")

print(f"Total users: {User.user_count}")  # Accessing static attribute
print(user1.user_count)  # Accessing static attribute via instance
print(user2.user_count)  # Accessing static attribute via instance