from crypto import encrypt_password, decrypt_password
from storage import load_data, save_data
from auth import setup_master_password, verify_master_password
setup_master_password()

if not verify_master_password():
    exit()
    
while True:

    print("\n===== PASSWORD MANAGER =====")
    print("1. Add Password")
    print("2. View Password")
    print("3. Search Password")
    print("4. Delete Password")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        website = input("Website: ")
        username = input("Username: ")
        password = input("Password: ")

        data = load_data()

        data[website] = {
            "username": username,
            "password": encrypt_password(password)
        }

        save_data(data)

        print("\n✅ Password Saved Successfully!")

    elif choice == "2":

        data = load_data()

        if not data:
            print("\n❌ No Password Saved")

        else:
            print("\n===== Saved Passwords =====")

            for website, details in data.items():

                print(f"\nWebsite : {website}")
                print(f"Username: {details['username']}")
                print(f"Password: {decrypt_password(details['password'])}")

    elif choice == "3":

        website = input("Enter Website Name: ")

        data = load_data()

        if website in data:

            print("\n===== Password Found =====")
            print(f"Website : {website}")
            print(f"Username: {data[website]['username']}")
            print(f"Password: {decrypt_password(data[website]['password'])}")

        else:

            print("\n❌ Website Not Found!")

    elif choice == "4":

        website = input("Enter Website Name to Delete: ")

        data = load_data()

        if website in data:

            del data[website]
            save_data(data)

            print("\n✅ Password Deleted Successfully!")

        else:

            print("\n❌ Website Not Found!")

    elif choice == "5":

        print("\n👋 Thank You for Using Password Manager!")
        break

    else:

        print("\n❌ Invalid Choice! Please Try Again.")