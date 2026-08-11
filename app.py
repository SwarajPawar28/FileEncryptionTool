from getpass import getpass
from crypto_utils import encrypt_file, decrypt_file

def main():
    print("=" * 55)
    print("           FILE ENCRYPTION & DECRYPTION TOOL")
    print("=" * 55)

    print("\n1. Encrypt File")
    print("2. Decrypt File")
    print("3. Exit")

    choice = input("\nEnter your choice: ")
    if choice == "1":
        file_path = input("Enter file path: ")
        password = getpass("Enter encrytion password: ")

        try:
            encrypted_file = encrypt_file(file_path, password)

            print("\n [+]File encrypted successfully!")
            print(f"[+] Encrypted file: {encrypted_file}")

        except FileNotFoundError:
            print("\n [-] File not found.")
        
        except Exception as error:
            print(f"\n[-] Error: {error}")

    elif choice =="2":
        file_path = input("Enter encrypted file path: ")
        password = getpass("Enter decryption password: ")

        try:
            decrypted_file = decrypt_file(file_path, password)

            print("\n[+] File decrypted successfully!")
            print(f"[+] Decrypted file: {decrypted_file}")

        except FileNotFoundError:
            print("\n[-] File not found.")

        except ValueError as error:
            print(f"\n[-] {error}")

        except Exception as error:
            print(f"\n[-] Error: {error}")

    elif choice == "3":
        print("\nExiting......")
        return

    else:
        print("\n [-] Invalid choice.")

if __name__ == "__main__":
        main()