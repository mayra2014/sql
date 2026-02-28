class Library:
    def __init__(self, list, name):
        self.bookList = list
        self.name = name
        self.lendDict = {}
    def displayBooks(self):
        print(f"We have following books in our library: {self.name}")
        for book in self.bookList:
            print(book)
    def lendBook(self, user, book):
        if book not in self.bookList:
            print("Sorry, this book is not available in our library.")
        elif book not in self.lendDict.keys():
            self.lendDict.update({book: user})
            print("Lender-Book database has been updated. You can take the book now.")
        else:
            print(f"Sorry, this book is already being used by {self.lendDict[book]}.")
    def addBook(self, book):
        self.bookList.append(book)
        print("Book has been added to the book list.")
    def returnBook(self, book):
        if book in self.lendDict.keys():
            self.lendDict.pop(book)
            print("Book has been returned. Thank you!")
        else:
            print("This book was not lent out from our library.")
if __name__ == '__main__':
    library = Library(['Python', 'Rich Dad Poor Dad', 'Harry Potter', 'C++', 'Algorithms by CLRS'], "CodeWithMayra")
    while True:
        print(f"Welcome to the {library.name} library. Enter your choice to continue.")
        print("1. Display Books")
        print("2. Lend a Book")
        print("3. Add a Book")
        print("4. Return a Book")
        user_choice = input()
        if user_choice not in ['1', '2', '3', '4']:
            print("Please enter a valid option.")
            continue
        else:
            user_choice = int(user_choice)
        if user_choice == 1:
            library.displayBooks()
        elif user_choice == 2:
            book = input("Enter the name of the book you want to lend: ")
            user = input("Enter your name: ")
            library.lendBook(user, book)
        elif user_choice == 3:
            book = input("Enter the name of the book you want to add: ")
            library.addBook(book)
        elif user_choice == 4:
            book = input("Enter the name of the book you want to return: ")
            library.returnBook(book)