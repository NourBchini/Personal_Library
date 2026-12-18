import sys
#The library section: is a section of the app that keeps track of books:    
        #I want to read: Reading wishlist 
        # Books I am currently reading: keeps track of how much of the book percentage 
        #is read , what chapter I am in, what page I am in 
        # every chapter: there is a reflection part: you can write a reflction on the book chapter. 
        # At the end of the book: you reflect on what you learned from the book
        #you can add books you already read in the past 


#WHISHLIST:

Book_wishlist = []
 

def collect_books_until_done (stop_word:str = "done") -> list[str]:
    books: list[str] = []

    while True: #because we do not know the exact number of books the user wants to add
                #we will use a while loop to keep asking for input until the user types "done"
        title = input(f"Enter the book title you wish to read ( or '{stop_word}' to finish):")

        if title.lower() == stop_word.lower():
                    break
        
        author = input(f"Enter the author of the book ( N/A if you do not know the author or '{stop_word}' to finish):")    
        books.append((title, author))

    return books

Book_wishlist = collect_books_until_done()
Look_up_hashtable = dict(Book_wishlist)
print ("Wishlist:", Book_wishlist)
print ("Lookup Hashtable:", Look_up_hashtable)


#FUNCTION TO LOOKUP FOR BOOKS BY AUTHOR OR NAME:

def lookup_book (input_title:str, input_author:str, Look_up_hashtable:dict, stop:str = "done") -> tuple:
    matches = []
    while True:
        choice = input(f"Are you looking for a book by title or author? (Enter 'title' or 'author') or type {stop} to exit: ").strip().lower()
        if choice.lower() == stop.lower():
            break
        if (choice != "title" and choice != "author"):
              print("Error: Please enter 'title' or 'author'.", file=sys.stderr)      
        #BY TITLE
        if choice == 'title':  
            input_title = input(f"Enter the title of the book you want to lookup or '{stop}' to finish: ").strip().lower()
            if input_title.lower().strip() == stop.lower():
                break

            for title, author in Look_up_hashtable.items():
                if title.lower().strip() == input_title:
                    #returning a list of all matches 
                    matches.append(input_title)
                    return (matches) 
            print("book not found")

        
        #BY AUTHOR               
        if choice == 'author':
            input_author = input(f"Enter the author of the book you want to lookup or '{stop}' to finish: ").strip().lower()
            if input_author == stop.lower():
                break

            for title, author in Look_up_hashtable.items():
                if author.lower().strip() == input_author:
                    #returning a list of all matches 
                    matches.append(input_author)
                    return (matches) 
            print("book not found")
            


result = lookup_book("", "", Look_up_hashtable)
print("Search result:", result)

#Removing a book from the wishlist 

def Remove_item (title_delete: str, Look_up_hashtable:dict):
    title_delete = input("What is the name of the book you wish to delete?")
    for title in Look_up_hashtable.keys():
        if title_delete.strip().lower() == title.strip().lower():
            Look_up_hashtable.pop(title)
            return ("Item Deleted")
    return "Item Not Found"    

print(Remove_item("", Look_up_hashtable))
print("Updated Lookup Hashtable:", Look_up_hashtable)

#BOOKS I ALREADY READ:


def collect_read_books_until_done (stop_word:str = "done") -> list[str]:
    read_books: list[str] = []

    while True: 
                
        title = input(f"Enter the book title you already read ( or '{stop_word}' to finish):")

        if title.lower() == stop_word.lower():
                    break
        
        author = input(f"Enter the author of the book ( N/A if you do not know the author or '{stop_word}' to finish):")    
        read_books.append((title, author))

    return read_books

Read_books = collect_read_books_until_done()
Readbooks_table = dict(Read_books)




print ("Read Books:", Read_books)

def book_progress (current_books: list, book_total_pages_number: int, chapter: int, curr_page_number, current_book_title: str,
                current_book_author: str) -> float:
    current_books = dict()

   #USER INPUT
    current_book_title = input ("Enter the title of the book you are currently reading:")
    current_book_author = input ("Enter the author of the book you are currently reading:")
    book_total_pages_number = int(input("Enter total number of pages in the book you are currenctly reading:"))
    chapter = int(input("What chapter are you in?"))
    curr_page_number = int(input("What page number you are currently in?"))


   #DATA FOR THE BOOKS
    current_books[current_book_title] = {
          "Author" : current_book_author,
          "Total book pages": book_total_pages_number,
          "Chapter": chapter,
          "Page Number": curr_page_number,   
          "reflection": {}  
    }

    #CALCULATE THE PERCENTAGE OF THE BOOK ALREADY DONE:
    percentage = (curr_page_number / book_total_pages_number) * 100
    return percentage









             

    




            
       
       
       
             






