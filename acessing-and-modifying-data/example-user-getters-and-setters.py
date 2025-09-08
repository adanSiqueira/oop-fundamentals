# Accessing and Modifying Data:
# 1. The traditional way: make the data private and use getters and setters.
# 2. The Pythonic way: use properties to manage access to attributes. 

from datetime import datetime
import re

class User:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email # making email "protected"
        self._password = password   # making password "protected"

    def get_email(self):
        print(f"Email accessed at {datetime.now().strftime("%d-%m-%Y %H:%M")}")
        return self._email

    def set_email(self, new_email):
        if not re.fullmatch(r"[^@]+@[^@]+\.[^@]+", new_email):
            raise ValueError("Invalid email format")
        self._email = new_email
    
       
# Example usage
user1 = User("john_doe", "  John_doe@gmail.com   ", password="12345")
print(user1.get_email())  # Accessing email using getter

user1.set_email("emailcerto@gmail.com")  # Trying to set an invalid email
print(user1.get_email())  # Accessing email using getter

