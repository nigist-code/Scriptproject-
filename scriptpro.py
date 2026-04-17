equipment_list = []
bookings = []
def add_equipment():
    name = input("Enter equipment name: ")
    equipment_list.append(name)
    print(f"{name} added successfully.\n")
def record_booking():
    if not equipment_list:
        print("No equipment available. Please add equipment first.\n")
        return
    student = input("Enter student name: ")
    equipment = input("Enter equipment name: ")
    date = input("Enter booking date (YYYY-MM-DD): ")
    time = input("Enter booking time (HH:MM): ")
    booked_by = input("Enter staff name (who is booking): ")
    if equipment not in equipment_list:
        print("Equipment not found.\n")
        return
    booking = {
        "student": student,
        "equipment": equipment,
        "date": date,
        "time": time,
        "booked_by": booked_by
    }

    bookings.append(booking)
    print("Booking recorded successfully.\n")
def view_bookings():
    if not bookings:
        print("No bookings found.\n")
        return
    print("\nBooking Records:")
    for b in bookings:
        print(f"Student: {b['student']}, Equipment: {b['equipment']}, "
              f"Date: {b['date']}, Time: {b['time']}, Booked By: {b['booked_by']}")
    print()
def search_bookings():
    keyword = input("Enter student or equipment name to search: ").lower()
    found = False
    for b in bookings:
        if (keyword in b['student'].lower() or 
            keyword in b['equipment'].lower()):
            print(f"Student: {b['student']}, Equipment: {b['equipment']}, "
                  f"Date: {b['date']}, Time: {b['time']}, Booked By: {b['booked_by']}")
            found = True
    if not found:
        print("No matching bookings found.\n")
    else:
        print()
def main():
    while True:
        print("=== Bright Minds Academy Booking System ===")
        print("1. Add Equipment")
        print("2. Record Booking")
        print("3. View Bookings")
        print("4. Search Bookings")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_equipment()
        elif choice == "2":
            record_booking()
        elif choice == "3":
            view_bookings()
        elif choice == "4":
            search_bookings()
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Try again.\n")
main()