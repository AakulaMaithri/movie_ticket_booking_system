movies=['bahubali','KGF','fida','paradise','Leo','Jawan']
show=["after noon show","night show","matni show"]
seats=['A1','A2','A3','A4','A5','A6','A7','A8','A9']
selected_seats=[]
booked_seats=[]

Booking_id=[1001,1002,1003,1004,1005,1006,1007,1008,1009,1010]
user_name = ['chintu', 'sai', 'mai']
booked_movies = ['Leo', 'Jawan', 'KGF']
cost=[150,200,150]
status=["confirmed","confirmed","cancelled"]
while True:
    print("="*5,"Welcome to movie ticket booking System","="*5)
    print("1.admin\n2.customer section\n3.Exit\n")
    ch =int(input("choose an option:"))
    if ch == 1:
        while True:

        
            print("1.Add movies\n2.Add shows\n3.Manage seats\n4.Delete shows\n5.View Bookings\n6.Exit\n")
            op = int(input("Enter an option:"))
            if op == 1:
                mv = input("Enter movies:")
                if mv in movies:
                    print('movie already existed')
                    
                else:
                    movies.append(mv)
                    print('succesfully added')
                    print(movies)
            elif op == 2:
                sh = input("Enter show time:")
                if sh in show:
                    print(" show time is existed")
                else:
                    show.append(sh)
                    print("successfully added")
            elif op == 3:
                update = input("Enter your seat no:")
                if update in seats:
                    print("Already existed")
                else:
                    seats.append(update)
                    print("added succesfully")
                    print(seats)
                
            elif op == 4:
                dlt = input("Enter which is you want to delete(show/movies):")
                if dlt == 'show':
                    show.remove('after noon show')
                    print("successfully deleted")
                    print(show)
                elif dlt == 'movies':
                    movies.pop(0)
                    print("succesffully deleted")
                    print(movies)
            elif op == 5:
                print("view all bookings")
                for i in range(len(user_name)):
                    
                    print("Booking_id:",Booking_id[i])
                    print("user_name:",user_name[i])
                    print("booked_movies:",booked_movies[i])
                    print("seats booked:",seats[i])
                    print("cost:",cost[i])
                    print("status:",status[i])
                    print()
                
            elif op == 6:
                print("Exit")
                break
    elif ch == 2:
        while True:
            print("1.View all movies\n2.View Showtimes\n3.Select seats\n4.Book tickets\n5.view booking\n6.Exit\n")
            sl = int(input("select options:"))
            if sl == 1:
                print(movies)
            elif sl == 2:
                print(show)
            elif sl == 3:
                print(seats)
                ss = input("select your seats:").split()
                for seat in ss:
                    if seat not in seats:
                        print(seat, "is an invalid seat")
                    elif seat in booked_seats:
                        print(seat, "is already booked")
                    elif seat in selected_seats:
                        print(seat, "is already selected")
                    else:
                        selected_seats.append(seat)
                        print("Your selected seats are:", selected_seats)
            elif sl == 4:
        
                print("Book your ticket")
                print("Available movies:",movies)
                mm = input("select which movie you want to watch:")
                if mm in movies:
                    print("Selected Movie:", mm)
                    print("Selected Seats:", selected_seats)

                    ticket_price = 150
                    number_of_tickets = len(selected_seats)
                    total_amount = ticket_price * number_of_tickets

                    print("Ticket Price:", ticket_price)
                    print("Number of Tickets:", number_of_tickets)
                    print("Total Amount:", total_amount)

                    booked_seats.extend(selected_seats)

                    print("=" * 10, "Your Ticket Is Booked Successfully", "=" * 10)

                    selected_seats.clear()
            elif sl == 5:
                print("view bookings")
                if not user_name:
                    print("No bookings available")
                else:
                    for i in range(len(user_name)):
                        print("Booking ID:", Booking_id[i])
                        print("User Name:", user_name[i])
                        print("Movie:", booked_movies[i])
                        print("Cost:", cost[i])
                        print("Status:", status[i])
                        print("-" * 30)
            elif sl == 6:
                print("EXIT")
                break
                    

     
            
        
    else:
        print("="*10,"Thank you for booking","="*10)
        break  
                
                
       
         



                   
       
