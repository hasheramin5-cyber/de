"""Interactive entry point for the Columnar Transposition Cipher."""

from encryption import encrypt
from decryption import decrypt


def main() -> None:
    print("=" * 48)
    print("       COLUMNAR TRANSPOSITION CIPHER")
    print("=" * 48)
    print("1. Encrypt")
    print("2. Decrypt")
    print("3. Exit")

    choice = input("\nSelect an option (1-3): ").strip()

    if choice == "1":
        text = input("Enter plaintext: ")
        key = input("Enter keyword: ")
        try:
            result = encrypt(text, key)
            print(f"\nCiphertext: {result}")
        except ValueError as error:
            print(f"Error: {error}")

    elif choice == "2":
        text = input("Enter ciphertext: ")
        key = input("Enter keyword: ")
        try:
            result = decrypt(text, key)
            print(f"\nDecrypted text: {result}")
        except ValueError as error:
            print(f"Error: {error}")

    elif choice == "3":
        print("Exiting.")
    else:
        print("Invalid option. Please run the program again and choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
