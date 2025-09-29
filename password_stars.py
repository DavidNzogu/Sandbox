"""
Create password
"""

# Minimum length
MIN_LENGTH = 8

# Ask for password
password = input("Enter a password: ")

# Loop until password meets minimum length
while len(password) < MIN_LENGTH:
    print(f"Password must be at least {MIN_LENGTH} characters long!")
    password = input("Enter a password: ")

# Print asterisks equal to password length
print('*' * len(password))
