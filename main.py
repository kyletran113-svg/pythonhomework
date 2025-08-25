print("Create your new password")
password = input()
special_character = "!@#$%^&*()-_=+[]{};:'\",.<>?/\\|`~"
has_length = len(password) >= 8
has_number = False
for character in password:
    if character.isdigit():
        has_number = True
has_special = False
for character in password:
    if character in special_character:
        has_special = True
if has_length and has_number and has_special:
    print("You created a password")
else:
    print("Password must be at least 8 characters, contain a number, and a special character.")
