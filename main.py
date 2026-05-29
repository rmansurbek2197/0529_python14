class TextEncryptionSystem:
    def __init__(self):
        self.cipher = {}
        self.reverse_cipher = {}

    def create_cipher(self, key):
        for i in range(26):
            self.cipher[chr(97 + i)] = chr(97 + (i + key) % 26)
            self.reverse_cipher[chr(97 + (i + key) % 26)] = chr(97 + i)

    def encrypt(self, text):
        encrypted_text = ""
        for char in text:
            if char.isalpha():
                if char.islower():
                    encrypted_text += self.cipher[char]
                else:
                    encrypted_text += self.cipher[char.lower()].upper()
            else:
                encrypted_text += char
        return encrypted_text

    def decrypt(self, text):
        decrypted_text = ""
        for char in text:
            if char.isalpha():
                if char.islower():
                    decrypted_text += self.reverse_cipher[char]
                else:
                    decrypted_text += self.reverse_cipher[char.lower()].upper()
            else:
                decrypted_text += char
        return decrypted_text


def main():
    system = TextEncryptionSystem()
    key = int(input("Enter the encryption key: "))
    system.create_cipher(key)
    while True:
        print("1. Encrypt text")
        print("2. Decrypt text")
        print("3. Quit")
        choice = input("Choose an option: ")
        if choice == "1":
            text = input("Enter the text to encrypt: ")
            print("Encrypted text: ", system.encrypt(text))
        elif choice == "2":
            text = input("Enter the text to decrypt: ")
            print("Decrypted text: ", system.decrypt(text))
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please choose again.")


if __name__ == "__main__":
    main()