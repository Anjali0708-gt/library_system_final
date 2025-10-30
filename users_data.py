from datetime import datetime, timedelta

users = [
    {"id": 1, "name": "Aarav", "borrowed": [{"book_id": 2, "borrow_date": datetime.now() - timedelta(days=25)}]},
    {"id": 2, "name": "Isha", "borrowed": [{"book_id": 3, "borrow_date": datetime.now() - timedelta(days=45)}]},
    {"id": 3, "name": "Rohan", "borrowed": [{"book_id": 4, "borrow_date": datetime.now() - timedelta(days=21)}]},
    {"id": 4, "name": "Priya", "borrowed": []},
    {"id": 5, "name": "Meera", "borrowed": []},
    {"id": 6, "name": "Ankit", "borrowed": [{"book_id": 6, "borrow_date": datetime.now() - timedelta(days=60)}]},
    {"id": 7, "name": "Kabir", "borrowed": [{"book_id": 1, "borrow_date": datetime.now() - timedelta(days=30)}]},
]