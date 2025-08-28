# Assignment 1: Design Your Own Class
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def describe(self):
        return f"'{self.title}' by {self.author}, {self.pages} pages."
    
    def read(self):
        return f"You started reading {self.title}"


# Inheritance Example (EBook extends Book)
class EBook(Book):
    def __init__(self, title, author, pages, file_size):
        # Call parent constructor
        super().__init__(title, author, pages)
        self.file_size = file_size
    
    # Polymorphism: override read() method
    def read(self):
        return f"You opened {self.title} on your e-reader (File size: {self.file_size}MB)"


# Create objects
book1 = Book("1984", "George Orwell", 328)
ebook1 = EBook("Digital Fortress", "Dan Brown", 356, 5)

# Test methods
print(book1.describe())
print(book1.read())

print(ebook1.describe())
print(ebook1.read())
