class CampusEvent:
    def __init__(self, title, category, ticket_price, available_seats):
        self.title = title
        self.category = category
        self.ticket_price = ticket_price
        self.available_seats = available_seats

    def book_tickets(self, quantity):
        if quantity <= self.available_seats:
            self.available_seats -= quantity
            return quantity * self.ticket_price
        return None

    def get_event_summary(self):
        return (
            f"[{self.category}] {self.title} - P{self.ticket_price:.2f} "
            f"(Seats Left: {self.available_seats})"
        )

    def cancel_tickets(self, bookings):
        booked_quantity = bookings.get(self.title, 0)
        quantity_text = input(
            f"Enter number of {self.title} tickets to cancel "
            f"(1-{booked_quantity}): "
        ).strip()
        try:
            quantity = int(quantity_text)
        except ValueError:
            print("Invalid quantity. Positive whole numbers only.")
            return

        if quantity <= 0 or quantity > booked_quantity:
            print("Invalid quantity. Enter a number of tickets you have booked.")
            return

        bookings[self.title] -= quantity
        self.available_seats += quantity
        if bookings[self.title] == 0:
            del bookings[self.title]
        print(
            f"Cancelled {quantity} ticket(s) for {self.title}. "
            f"Seats left: {self.available_seats}."
        )

    def choose_booked_event(events, bookings):
        print("\n--- CANCEL TICKETS ---")
        booked_events = [
            event for event in events if bookings.get(event.title, 0) > 0
        ]
        if not booked_events:
            print("There are no tickets to cancel.")
            return None

        for number, event in enumerate(booked_events, start=1):
            print(f"[{number}] {event.title} - {bookings[event.title]} ticket(s)")

        choice = input("Enter event number to cancel, or type 'back': ").strip()
        if choice.lower() == "back":
            return None

        try:
            event_number = int(choice)
            if event_number < 1 or event_number > len(booked_events):
                print("Invalid event number.")
                return None
        except ValueError:
            print("Invalid event number.")
            return None

        return booked_events[event_number - 1]


def print_header(title):
    print("------------------------------")
    print(title)
    print("------------------------------")


def book_tickets(events, bookings):
    print("\n--- AVAILABLE EVENTS ---")
    for number, event in enumerate(events, start=1):
        print(f"[{number}] {event.get_event_summary()}")

    print("\n--- BOOKING ---")
    while True:
        choice = input(
            "Enter event number to book, 'cancel' to cancel tickets, "
            "or 'done' to finish: "
        ).strip()

        if choice.lower() == "done":
            return
        if choice.lower() == "cancel":
            event = CampusEvent.choose_booked_event(events, bookings)
            if event is not None:
                event.cancel_tickets(bookings)
            continue

        try:
            event_number = int(choice)
            if event_number < 1 or event_number > len(events):
                print("Invalid event number.")
                continue
        except ValueError:
            print("Invalid event number.")
            continue

        event = events[event_number - 1]
        quantity_text = input(
            f"Enter number of tickets for [{event.category}] "
            f"{event.title}: "
        ).strip()

        try:
            quantity = int(quantity_text)
        except ValueError:
            print("Invalid quantity. Positive whole numbers only.")
            continue

        if quantity <= 0:
            print("Invalid quantity. Positive whole numbers only.")
            continue

        if quantity > event.available_seats:
            print("Not enough seats available.")
            continue

        cost = event.book_tickets(quantity)
        if cost is None:
            print("Not enough seats available.")
            continue

        bookings[event.title] = bookings.get(event.title, 0) + quantity
        print(
            f"Successfully booked {quantity} ticket(s) for "
            f"{event.title} (P{cost:.2f}). "
            f"Seats left: {event.available_seats}."
        )


def print_receipt(events, bookings):
    print()
    print_header("Checkout Receipt")
    grand_total = 0.0
    for title, quantity in bookings.items():
        event = next(item for item in events if item.title == title)
        cost = quantity * event.ticket_price
        grand_total += cost
        print(f"- {quantity}x {event.title}: P{cost:.2f}")

    if bookings:
        print("----------------------------------------------")
    print(f"Grand Total: P{grand_total:.2f}")
    print("----------------------------------------------")


def main():
    events = [
        CampusEvent("Battle of the Bands", "Music", 25.00, 30),
        CampusEvent("Basketball Tournament", "Sports", 10.00, 12),
        CampusEvent("Movie Night", "Entertainment", 15.00, 50),
        CampusEvent("Coding Workshop", "Tech", 10.00, 20),
    ]

    bookings = {}
    print_header("Welcome to UEP campus event kiosk!!")

    book_tickets(events, bookings)
    while bookings:
        print_receipt(events, bookings)
        choice = input(
            "Confirm booking, make changes, or cancel tickets? "
            "[confirm/change/cancel]: "
        ).strip().lower()

        if choice == "confirm":
            break
        if choice == "change":
            book_tickets(events, bookings)
        elif choice == "cancel":
            event = CampusEvent.choose_booked_event(events, bookings)
            if event is not None:
                event.cancel_tickets(bookings)
        else:
            print("Please enter 'confirm', 'change', or 'cancel'.")

    if not bookings:
        print_receipt(events, bookings)
    print("Thank you for using the UEP Campus Event Kiosk!")


if __name__ == "__main__":
    main()
