#Ticket Booking System
seats = {i: "Available" for i in range(1, 51)}  # 50 seats available

while (True):
    print("""\n--- Ticket Booking System ---
           1. Show Available Seats
           2. Book a Seat
           3. Cancel a Booking
           4. View Booked Tickets
           5. Exit """)

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nAvailable Seats:")
        for seat, status in seats.items():
            #print(f"Seat {seat}: {status}")
            print(seat)

    elif choice == "2":
        seat_no = int(input("Enter seat number (1-50) to book: "))

        if seat_no in seats and seats[seat_no] == "Available":

            name = input("Enter your name: ")
            seats[seat_no] = name  # Book the seat
            print(f"Seat {seat_no} booked successfully for {name}.")

        else:
            print("Sorry, this seat is already booked or invalid!")


    elif choice == "3":
        seat_no = int(input("Enter seat number to cancel: "))

        if seat_no in seats and seats[seat_no] != "Available":
            print(f"Booking canceled for {seats[seat_no]}.")
            seats[seat_no] = "Available"

        else:
            print("Invalid seat number or seat not booked!")


    elif choice == "4":
        print("\nBooked Seats:")
        booked = {seat: name for seat, name in seats.items() if name != "Available"}

        if booked:
            for seat, name in booked.items():
                print(f"Seat {seat}: {name}")
        else:
            print("No bookings yet.")


    elif choice == "5":
        print("Thank you")
        break

    else:
        print("Invalid choice")
        