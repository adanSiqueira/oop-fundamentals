import sys
import os
import re

class User:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email
        self.password = password

    @property
    def email(self):
        print("Email accessed")
        return self._email
    
    @email.setter
    def email(self, new_email):
        if not re.fullmatch(r"[^@]+@[^@]+\.[^@]+", new_email):
            raise ValueError("Invalid email format")
        self._email = new_email

user1 = User("john_doe", "john@gmail.com", "12345")
print(user1.email)  # Direct access to email attribute
user1.email = "jaojao@bol.com"
print(user1.email)  # Accessing email after modification"