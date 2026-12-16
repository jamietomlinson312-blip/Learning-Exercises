# A script for creating and managing a library inventory - practices concepts around object oriented programming, lists and classes

class Book:
    def __init__(self, title, author, availability) -> None: # initialise Book class with attributes
        self.title = title
        self.author = author
        self.availability = availability

class Library:
    def __init__(self) -> None:
        self.bookCollection = [] # initialise with empty list

    def addBook(self, book):
        self.bookCollection.append(book) # method to add books to bookCollection list

    def searchByTitle(self):
        userInput = input("Enter title to search: ") # method for searching book titles based on user input
        userInput = userInput.lower()
        titleSearch = [book for book in self.bookCollection if book.title.lower() == userInput] # search function: filtering using list comprehension
        if titleSearch != []:
            for title in titleSearch:
                print(f'Title "{title.title}" availability: {title.availability}') # looping through the list of matching titles 
        else:
            print("Title not found")

    def searchByAuthor(self):
        userInput = input("Enter author to search: ") # method for searching books by author
        userInput = userInput.lower()
        authorSearch = [book for book in self.bookCollection if book.author.lower() == userInput]
        if authorSearch != []:
            for title in authorSearch:
                print(f'{title.title}, availability: {title.availability}')
        else:
            print("Author not found")

    def updateAvailability(self):
        print("current library:")
        for book in self.bookCollection:
            print(f'"{book.title}" availability: {book.availability}')
        userBook = input("Enter book title to update: ").lower()
        userNumber = int(input("Enter new availability: "))
        try:
            for book in self.bookCollection:
                if book.title.lower() == userBook:
                    book.availability = userNumber
                    print(f'New availability for "{book.title}" {book.availability}')
        except:
            print("Error")

newLibrary = Library() # creating instance of Library object

book1 = Book("Lord of the Rings", "JRR Tolkien", 10) # creating instances of Book object with different properties (e.g title, author and availability)
book2 = Book("The Hobbit", "JRR Tolkien", 5)
book3 = Book("The Northern Lights", "Phillip Pullman", 20)
book4 = Book("The Subtle Knife", "Phillip Pullman", 60)

bookList = [book1, book2, book3, book4] # adding Book objects to newLibrary using addBook method
for book in bookList:
    newLibrary.addBook(book)

newLibrary.searchByTitle()
newLibrary.searchByAuthor()
newLibrary.updateAvailability()