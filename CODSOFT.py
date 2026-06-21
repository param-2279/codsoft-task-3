import random
import string


def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def main():
    print("===== PASSWORD GENERATOR =====")

    try:
        length = int(input("Enter the desired password length: "))

        if length <= 0:
            print("Password length must be greater than 0.")
            return

        password = generate_password(length)
        print("\nGenerated Password:", password)

    except ValueError:
        print("Invalid input! Please enter a valid number.")


if __name__ == "__main__":
    main()