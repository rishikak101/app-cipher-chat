def encrypt(message, shift):
    result = ""

    for char in message:
        if char.isupper():
            result += chr((ord(char) - ord("A") + shift) % 26 + ord("A"))
        elif char.islower():
            result += chr((ord(char) - ord("a") + shift) % 26 + ord("a"))
        else:
            result += char

    return result


def decrypt(message, shift):
    return encrypt(message, -shift)


print("===== CIPHER CHAT =====")

while True:
    print("\n1. Encrypt Message")
    print("2. Decrypt Message")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        message = input("Enter your message: ")

        try:
            shift = int(input("Enter shift value: "))
            print("Encrypted Message:", encrypt(message, shift))
        except ValueError:
            print("Please enter a valid number!")

    elif choice == "2":
        message = input("Enter encrypted message: ")

        try:
            shift = int(input("Enter shift value: "))
            print("Decrypted Message:", decrypt(message, shift))
        except ValueError:
            print("Please enter a valid number!")

    elif choice == "3":
        print("Thank you for using Cipher Chat!")
        break

    else:
        print("Invalid choice! Try again.")