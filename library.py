from datetime import datetime, timedelta
from books_data import books
from users_data import users

class Library:
    def __init__(self):
        self.books = books
        self.users = users
        self.next_book_id = max(b["id"] for b in self.books) + 1 if self.books else 1

    def display_books(self):
        print(f"\n{'ID':<4} {'Title':<40} {'Edition':<10} {'Language':<10} {'Status'}")
        print("-" * 80)
        for b in self.books:
            status = "Available" if b["available"] else "Borrowed"
            print(f"{b['id']:<4} {b['title']:<40} {b['edition']:<10} {b['language']:<10} {status}")

    def add_book(self, title, edition, language):
        for b in self.books:
            if (b['title'].lower() == title.lower() and
                b['edition'].lower() == edition.lower() and
                b['language'].lower() == language.lower()):
                print("This book edition and language already exist.")
                return
        new_book = {
            "id": self.next_book_id,
            "title": title,
            "edition": edition,
            "language": language,
            "available": True
        }
        self.books.append(new_book)
        self.next_book_id += 1
        print(f"Book added successfully: {title}")

    def borrow_book(self, user_id, book_title, language):
        """Borrow a book using title and language."""
        user = next((u for u in self.users if u["id"] == user_id), None)
        if not user:
            print("User not found.")
            return

        # Match books by title (case-insensitive)
        matching_books = [b for b in self.books if book_title.lower() in b["title"].lower()]

        if not matching_books:
            print(f"No books found for '{book_title}'.")
            self.recommend_books(book_title)
            return

        # Filter by requested language
        language_match = [b for b in matching_books if b["language"].lower() == language.lower()]

        if not language_match:
            print(f"'{book_title}' is not available in {language}.")
            available_langs = [b["language"] for b in matching_books if b["available"]]
            if available_langs:
                langs = ", ".join(set(available_langs))
                print(f"But it is available in: {langs}.")
            else:
                print(f"No available copies of '{book_title}' in any language.")
            self.recommend_books(book_title)
            return

        # Check availability
        available_book = next((b for b in language_match if b["available"]), None)
        if not available_book:
            print(f"All copies of '{book_title}' ({language}) are currently borrowed.")
            self.recommend_books(book_title)
            return

        # Borrow the available book
        available_book["available"] = False
        user["borrowed"].append({
            "book_id": available_book["id"],
            "borrow_date": datetime.now()
        })
        print(f"{user['name']} borrowed '{available_book['title']}' ({available_book['language']}) successfully.")

    def return_book(self, user_id, book_title):
        """Return a book using its title (language optional)."""
        user = next((u for u in self.users if u["id"] == user_id), None)
        if not user:
            print("User not found.")
            return

        borrowed_books = [
            b for b in user["borrowed"]
            if any(bk for bk in self.books if bk["id"] == b["book_id"]
                   and book_title.lower() in bk["title"].lower())
        ]

        if not borrowed_books:
            print("This book was not borrowed by this user.")
            return

        record = borrowed_books[0]
        book = next((b for b in self.books if b["id"] == record["book_id"]), None)
        borrow_date = record["borrow_date"]
        overdue_days = (datetime.now() - borrow_date).days - 20
        fine = 15 * overdue_days if overdue_days > 0 else 0

        book["available"] = True
        user["borrowed"].remove(record)

        if fine > 0:
            print(f"Returned '{book['title']}' with fine Rs.{fine} (overdue by {overdue_days} days).")
        else:
            print(f"Returned '{book['title']}' successfully with no fine.")

    def recommend_books(self, keyword):
        """Show similar or available book recommendations."""
        print("\nRecommended available books:")
        matches = [b for b in self.books if keyword.lower() in b["title"].lower() and b["available"]]
        if not matches:
            fallback = [b for b in self.books if b["available"]]
            if fallback:
                for b in fallback[:5]:
                    print(f" - {b['title']} ({b['language']})")
            else:
                print("No available books to recommend.")
        else:
            for b in matches[:5]:
                print(f" - {b['title']} ({b['language']})")

    def show_fines(self):
        """Display fines for all users."""
        print(f"\n{'User':<10} {'Book':<30} {'Fine (Rs)':<10}")
        print("-" * 50)
        for u in self.users:
            total_fine = 0
            for record in u["borrowed"]:
                book = next((b for b in self.books if b["id"] == record["book_id"]), None)
                overdue_days = (datetime.now() - record["borrow_date"]).days - 20
                fine = 15 * overdue_days if overdue_days > 0 else 0
                if fine > 0:
                    print(f"{u['name']:<10} {book['title']:<30} {fine:<10}")
                    total_fine += fine
            if total_fine == 0:
                print(f"{u['name']:<10} {'No pending fines':<30}")
