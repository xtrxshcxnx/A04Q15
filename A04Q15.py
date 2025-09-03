num_tickets = int(input("Enter the number of tickets you would like to book: "))

if num_tickets > 0:
    for i in range(1, num_tickets + 1):
        print(f"Ticket number {i} booked.")