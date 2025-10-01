import random
import string

print("--- WELCOME TO PASSWORD GENERATOR ---")

def generate_password(length, complexity):
    if complexity == 1:
        chars = string.ascii_letters
    
    elif complexity == 2:
        chars = string.ascii_letters + string.digits
    
    elif complexity == 3:
        chars = string.ascii_letters + string.digits + string.punctuation
    
    else:
        return "Invalid complexity level!"
    
    # Generate password
    password = ''.join(random.choice(chars) for _ in range(length))
    return password


length = int(input("Enter password length: "))
print("Choose complexity level")
print("1 - Easy ")
print("2 - Medium ")
print("3 - Strong ")

complexity = int(input("Enter complexity level : "))

password = generate_password(length, complexity)
print("Generated Password:", password)