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

def lookup_book (input_title:str, input_author:str, Look_up_hashtable:dict) -> tuple:
    choice = input("Are you looking for a book by title or author? (Enter 'title' or 'author'): ").strip().lower()

    if choice == 'title':  
       input_title = input("Enter the title of the book you want to lookup: ")
       for title, author in Look_up_hashtable.items():
            if title == input_title:
                return (Look_up_hashtable[input_title])
                       
    if choice == 'author':  
        input_author = input("Enter the author of the book you want to lookup: ")
        for title, author in Look_up_hashtable.items():
            if author == input_author:
                return (Look_up_hashtable[input_author])
    




            
       
       
       
             






