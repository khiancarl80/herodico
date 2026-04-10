class Book_khb:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    
    def display_book_khb(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Year:", self.year)
        print()

book1_khb = Book_khb("Python Programming", "John Smith", 2022)
book2_khb = Book_khb("Data Science Basics", "Jane Doe", 2021)
book3_khb = Book_khb("Web Development", "Mike Johnson", 2023)

book1_khb.display_book_khb()
book2_khb.display_book_khb()
book3_khb.display_book_khb()
