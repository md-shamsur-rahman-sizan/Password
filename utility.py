# Importing Modules
import secrets
import string
import random

# Defining Create_Strong_Password Function
def create_strong_password(length = 13):
    # Assigning Values for Password
    attributes = string.ascii_letters + string.digits + string.punctuation
    
    # Creating password array
    password = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation),
    ]

    # Creating the full password
    password += [secrets.choice(attributes) for _ in range(length - 4)]

    # Shuffling the password for better safety (Prevent Hacking)
    secure_gen = random.SystemRandom()
    secure_gen.shuffle(password)

    return "".join(password)