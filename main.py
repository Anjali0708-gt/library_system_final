from library import Library
from menu import admin_menu, user_menu

def main():
    lib = Library()
    print("Welcome to the Smart Library System")
    role = input("Are you an admin or user? ").strip().lower()

    if role == "admin":
        name = input("Enter admin name: ").strip()
        password = input("Enter admin password: ").strip()
        if name == "anjali" and password == "1234567":
            print("Admin login successful.")
        else:
            print("Invalid admin credentials.")
            return

        while True:
            choice = admin_menu()
            if choice == "1":
                lib.display_books()
            elif choice == "2":
                title = input("Enter title: ").strip()
                edition = input("Enter edition: ").strip()
                language = input("Enter language: ").strip()
                lib.add_book(title, edition, language)
            elif choice == "3":
                lib.show_fines()
            elif choice == "4":
                print("Goodbye Admin!")
                break
            else:
                print("Invalid choice. Please try again.")

    elif role == "user":
        name = input("Enter your name: ").strip()
        user = next((u for u in lib.users if u["name"].lower() == name.lower()), None)
        if not user:
            print("User not found.")
            return

        while True:
            choice = user_menu()
            if choice == "1":
                lib.display_books()
            elif choice == "2":
             
              book_name = input("Enter book name to borrow: ").strip()
              language = input("Enter preferred language: ").strip()
              lib.borrow_book(user["id"], book_name, language)

            elif choice == "3":
                book_name = input("Enter book name to return: ").strip()
                lib.return_book(user["id"], book_name)
            elif choice == "4":
                print("Goodbye User!")
                break
            else:
                print("Invalid choice. Please try again.")
    else:
        print("Invalid role entered.")

if __name__ == "__main__":
    main()
