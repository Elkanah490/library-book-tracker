FILENAME = "books.txt"
books=[]

def load_books():
    books=[]
    try:
        with open (FILENAME, "r") as f:
            for line in f:
                line=line.strip()
                if line:
                    title,name,year=line.split("|")
                    books.append({"title": title,"name": name,"year": year})

    except FileNotFoundError:
        pass
    return books

def save_books(books):
    with open(FILENAME, "w") as f:
        for book in books:
            line=f"{book['title']}|{book ['name']}|{book ['year']}\n"
            f.write(line)


def add_book(books):
    print("\n---Add A Book---")
    title=input("Enter the title of a Book: ").strip()
    name=input("Enter the name of author: ").strip()

    try:
        year=int(input("Enter year of publishing: ").strip())
    except ValueError:
        print("Year must be a number.")
        return

    if not title:
        print("Title cannot be empty.")
        return
    books.append({"title": title, "name": name, "year":year})
    save_books(books)
    print(f"Book '{title}' added succesfully.")

def view_books(books):
    print("\n---All Books---")
    if not books:
        print("No books available")
        return
    for i, book in enumerate(books):
        print(f"{i+1}.{book['title']}")
        print(f" Name: {book['name']}")
        print(f" Year: { book['year']}")

def find_book(books, search_term):
    search_term=search_term.lower()
    for book in books:
        if search_term in book["title"].lower() or search_term in book["name"].lower():
            return book
    return None

def search_book(books):
    print("\n---Search books---")
    if not books:
        print("No books to search")
        return
    search_term=(input("Enter a title or Author of the book: ")).strip()
    book = find_book(books,search_term)

    if book:
        print(f"\nFound:")
        print(f"  Title  : {book['title']}")
        print(f"  Name : {book['name']}")
        print(f"  Year : {book['year']}")

    else:
        print(f"No book found with title '{search_term}'.")


def delete_book(books):
    print("\n ---Delete Book---")
    title=(input("Enter the title of book you want to delete: "))
    book = find_book(books,title)

    if book :
        books.remove(book)
        save_books(books)
        print(f"Book '{book['title']}' deleted.")
    else:
        print(f"Title of the book not found {' title'}.")
        return
    

def update_book(books):
    print("\n---Update a Book---")
    title=input("Enter the title of book to update").strip()
    book=find_book(books, title) 

    if not book:
        print(f"No title of the book found to update {'title'} ")
        return
    print(f"Updating '{book['title']}' — press Enter to keep current value.")

    new_title = input(f"  Title  [{book['title']}]: ").strip()
    new_author = input(f"  Author [{book['name']}]: ").strip()
    new_year = input(f"  Year [{book['year']}]: ").strip()

    if new_title:
        book["title"] = new_title
    if new_author:
        book["name"] = new_author
    if new_year:
        try:
            book["year"] = int(new_year)
        except ValueError:
            print("Year must be a number. Keeping old value")
    
    save_books(books)
    print("Book updated successfully.")

def newest_book(books):
    print("\n---Show Newest Book---")
    if not books:
        print("No books To show")
        return
    
    newest=books[0]
    
    for book in books:
        if int(book["year"]>newest["year"]):
            newest=book
    print(f"Title: {newest ['title']}")
    print(f"Author: {newest ['name']}")
    print(f"Year: {newest ['year']}")
    

def show_menu():
    print("\n========== Library Book Tracker ==========")
    print("1. Add Book")
    print("2. View all Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Update Book")
    print("6. Newest Book")
    print("7. Exit")
    print("==================================")

def main():
    books=load_books()
    print(f"Loaded {len(books)} books.")

    while True:
        show_menu()
        choice = input("Choose an option(1-7): ").strip()
        if choice == "1":
            add_book(books)
        elif choice == "2":
            view_books(books)
        elif choice == "3":
            search_book(books)
        elif choice == "4":
            delete_book(books)
        elif choice == "5":
            update_book(books)
        elif choice == "6":
            newest_book(books)
        elif choice=="7":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-7.")

if __name__ == "__main__":
    main()



    


    


    

        



    



    
    





    





                
