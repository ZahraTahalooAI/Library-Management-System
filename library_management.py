print("====================LIBRARY BOOK=====================")
library = []

def add_book():
    book_name = input("Enter book name: ")
    author = input("Enter author: ")
    years = int(input("Enter year:"))

    book = {
        "name" : book_name,
        "author" : author,
        "year" : years,
        "status" : "Available"
        }
    return book

def show_books(library):
    for book in library:
        print("Book Name:", book["name"])
        print("Author: ", book["author"])
        print("Year: ", book["year"])
        print("Status:" , book["status"])

def search_book(library):
    search_name = input("What book are you looking for? ")
    for book in library:
        if book["name"] == search_name:
            print(book)
            break
    else:
        print("Book not found!")

def borrow_book(library):
    book_name = input("Enter book name: ")
    for book in library:
        if book["name"] == book_name:
            if book["status"] == "Available":
                book["status"] = "Borrowed"
                print("Book borrowed successfully!")

            else:
                print("This book is already borrowed!")
            break

    else:
        print("Book not found!")

def return_book(library):
    book_name = input("Enter book name: ")
    for book in library:
        if book["name"] == book_name:
            if book["status"] == "Borrowed":
                book["status"] = "Available"
                print("Book return successfully!")
            else:
                print("The book is not borrowed!")
            break
    else:
        print("Book not found!")

def count_books(library):
    total_book = len(library)
    print("Total books:" , total_book)

def main():
    while True:
        print("========== LIBRARY MANAGEMENT ==========")
        print("1. Add Book")
        print("2. Show Books")
        print("3. Search Book")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. Count Books")
        print("7. Exit")
        choise = input("Choose an option: ")
        if choise == "1":
            library.append(add_book())
        elif choise == "2":
            show_books(library)
        elif choise == "3":
            search_book(library)
        elif choise == "4":
            borrow_book(library)
        elif choise == "5":
            return_book(library)
        elif choise == "6":
            count_books(library)
        elif choise == "7":
            print("Goodbye!") 
            break
        else:
            print("Invalid choice!")  

main() 
print("==========================================")
