import random
import string

def generate_password(length, include_digits=True, include_special_chars=True):
   
    characters = string.ascii_letters  # Start with uppercase and lowercase letters

    if include_digits:
        characters += string.digits
    if include_special_chars:
        characters += string.punctuation

    if not characters:  # Handle case where no character types are selected
        return "Error: No character types selected for password generation."

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

if __name__ == "__main__":
    print("--- Password Generator ---")

    while True:
        try:
            password_length = int(input("Enter desired password length (e.g., 12): "))
            if password_length <= 0:
                print("Password length must be a positive number.")
            else:
                break
        except ValueError:
            print("Invalid input. Please enter a number for the length.")

    while True:
        include_digits_input = input("Include numbers? (yes/no): ").lower()
        if include_digits_input in ["yes", "y"]:
            include_digits_flag = True
            break
        elif include_digits_input in ["no", "n"]:
            include_digits_flag = False
            break
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")

    while True:
        include_special_chars_input = input("Include special characters? (yes/no): ").lower()
        if include_special_chars_input in ["yes", "y"]:
            include_special_chars_flag = True
            break
        elif include_special_chars_input in ["no", "n"]:
            include_special_chars_flag = False
            break
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")

    generated_password = generate_password(password_length, include_digits_flag, include_special_chars_flag)
    print(f"\nYour generated password: {generated_password}")