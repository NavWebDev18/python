"""
    Create a class Movie with the following

    Attributes:

    movie_name: name of the movie
    total_seats: total seats avaliable in the theatre 
    ticket_price : price per ticket 
    booked_seats: start at 0

    Methods: 

    book_ticket() : books the given number of  tickets. if enough seats available,
    confirm the booking and show the total amount to pay. If not, 
    show Sorry not enough seats are available.

    show_status() : display movie name, Seats available, and seats booked so far

"""

class Movie:

    def __init__(self,movie_name:str, total_seats:int, ticket_price:int) -> None:
        self.movie_name = movie_name 
        self.total_seats = total_seats 
        self.ticket_price = ticket_price 
        self.booked_seats = 0 

    def book_ticket(self,number_of_tickets:int) -> None:
        if number_of_tickets > self.total_seats:
            print("Sorry not enough seats are available...😔")
        else:
            self.booked_seats += number_of_tickets
            self.total_seats -= number_of_tickets
            print("Your tickets are booked...😃")
            print(f"Total price: {number_of_tickets * self.ticket_price}\n")

    def show_status(self):
        print(f"movie name: {self.movie_name}")
        print(f"Seats available: {self.total_seats}")
        print(f"booked seats: {self.booked_seats}\n")

movie = Movie("With Love",100,100) 
movie.show_status()
movie.book_ticket(10)
movie.show_status()

movie.book_ticket(100)