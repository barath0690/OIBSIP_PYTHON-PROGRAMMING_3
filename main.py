
import random
import string

def get_password_length():
    while True:
        try:
            length = int(input("Enter password length (minimum 4): "))
            if length < 4:
                print("Password length should be at least 4.")
            else:
                return length
        except ValueError:
            print("Please enter a valid number.")

def get_character_preferences():
    print("Choose character types to include:")
    use_letters = input("Include letters? (y/n): ").lower() == 'y'
    use_digits = input("Include numbers? (y/n): ").lower() == 'y'
    use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

    if not (use_letters or use_digits or use_symbols):
        print("At least one character type must be selected.")
        return get_character_preferences()

    return use_letters, use_digits, use_symbols

def generate_password(length, use_letters, use_digits, use_symbols):
    characters = ""
    if use_letters:
        characters += string.ascii_letters
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    return ''.join(random.choice(characters) for _ in range(length))

def main():
    print(" Random Password Generator ")
    length = get_password_length()
    use_letters, use_digits, use_symbols = get_character_preferences()
    password = generate_password(length, use_letters, use_digits, use_symbols)
    print(f"\nGenerated Password: {password}")

if __name__ == "__main__":
    main()
