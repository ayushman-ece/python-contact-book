import random
import string
def get_password_length():
    """Get a valid password length from the user."""

    while True:
        try:
            length = int(input("🔢 Enter password length: "))

            if length > 0:
                return length
            else:
                print("❌ Length must be greater than 0.")

        except ValueError:
            print("❌ Please enter a valid number.")
            

def get_character_pool():
    """Build the character pool based on user choices."""

    characters = ""

    if input("Include Uppercase? (y/n): ").lower() == "y":
        characters += string.ascii_uppercase

    if input("Include Lowercase? (y/n): ").lower() == "y":
        characters += string.ascii_lowercase

    if input("Include Numbers? (y/n): ").lower() == "y":
        characters += string.digits

    if input("Include Symbols? (y/n): ").lower() == "y":
        characters += string.punctuation

    return characters

def generate_password(length, characters):
    """Generate a random password."""

    password = ""

    for _ in range(length):
        password += random.choice(characters)

    return password

length = get_password_length()

characters = get_character_pool()

if not characters:
    print("\n❌ You must select at least one character type.")
else:
    password = generate_password(length, characters)

    print("\n🔐 Generated Password:")
    print(password)