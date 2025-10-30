def admin_menu():
    print("\n=== ADMIN MENU ===")
    print("1. View all books")
    print("2. Add new book")
    print("3. View all fines")
    print("4. Exit")
    return input("Enter your choice: ").strip()

def user_menu():
    print("\n=== USER MENU ===")
    print("1. View available books")
    print("2. Borrow a book")
    print("3. Return a book")
    print("4. Exit")
    return input("Enter your choice: ").strip()
