import hashlib

# Function to hash a password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Stored password (hashed version of "mypassword123")
stored_password_hash = hash_password("mypassword123")

# User login
user_input = input("Enter your password: ")
user_input_hash = hash_password(user_input)

# Check password
if user_input_hash == stored_password_hash:
    print("Access Granted ✅")
else:
    print("Access Denied ❌")
