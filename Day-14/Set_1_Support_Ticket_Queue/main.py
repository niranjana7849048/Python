from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
from heapq import heappush, heappop
from operator import attrgetter


@dataclass
class Ticket:
    ticket_no: str
    user: str
    summary: str
    priority: int
    created_at: datetime
    category: str
    resolved: bool

    def __str__(self):
        status = "Resolved" if self.resolved else "Open"
        return (
            f"{self.ticket_no} | {self.user:<8} | "
            f"P{self.priority} | {self.category:<10} | {status}"
        )


def create_tickets():
    raw_data = [
        ("T001", "Asha", "Login issue", 5, "2026-11-01 09:00", "Access", False),
        ("T002", "Ravi", "Payment failed", 4, "2026-11-01 09:10", "Payment", False),
        ("T003", "Asha", "Login issue", 3, "2026-11-01 09:30", "Access", False),
        ("T004", "Meena", "Page not loading", 3, "2026-11-01 09:40", "Technical", True),
        ("T005", "Kiran", "Password reset", 2, "2026-11-01 10:00", "Access", False),
        ("T006", "John", "Refund request", 4, "2026-11-01 10:10", "Payment", False),
        ("T007", "Priya", "Account locked", 5, "2026-11-01 10:20", "Access", True),
        ("T008", "Ravi", "Payment failed", 2, "2026-11-01 10:30", "Payment", True),
        ("T009", "Arun", "App crash", 5, "2026-11-01 10:40", "Technical", False),
        ("T010", "Divya", "Delivery delay", 3, "2026-11-01 10:50", "Delivery", False),
        ("T011", "Sara", "Invoice request", 1, "2026-11-01 11:00", "Billing", False),
        ("T012", "Vijay", "Wrong item received", 4, "2026-11-01 11:10", "Delivery", True),
        ("T013", "Nila", "Unable to register", 2, "2026-11-01 11:20", "Access", False),
        ("T014", "Rohan", "Card declined", 5, "2026-11-01 11:30", "Payment", False),
        ("T015", "Kiran", "Password reset", 4, "2026-11-01 11:40", "Access", True),
        ("T016", "Isha", "Missing points", 2, "2026-11-01 11:50", "Account", False),
        ("T017", "Manoj", "Slow application", 3, "2026-11-01 12:00", "Technical", False),
        ("T018", "Leena", "Cancel order", 2, "2026-11-01 12:10", "Delivery", True),
        ("T019", "Dev", "Duplicate charge", 5, "2026-11-01 12:20", "Payment", False),
        ("T020", "Aman", "Change address", 1, "2026-11-01 12:30", "Account", True),
        ("T021", "Tara", "Profile update", 1, "2026-11-01 12:40", "Account", False),
        ("T022", "Naveen", "Order tracking", 3, "2026-11-01 12:50", "Delivery", True),
        ("T023", "Maya", "Email not received", 2, "2026-11-01 13:00", "Technical", False),
        ("T024", "Divya", "Delivery delay", 5, "2026-11-01 13:10", "Delivery", False),
        ("T025", "Sanjay", "Subscription issue", 4, "2026-11-01 13:20", "Billing", False),
        ("T026", "Rita", "Unable to logout", 2, "2026-11-01 13:30", "Technical", False),
        ("T027", "Karthik", "Return request", 3, "2026-11-01 13:40", "Delivery", True),
        ("T028", "Anu", "Update phone number", 1, "2026-11-01 13:50", "Account", False),
        ("T029", "Aman", "Change address", 4, "2026-11-01 14:00", "Account", False),
        ("T030", "Zoya", "System unavailable", 5, "2026-11-01 14:10", "Technical", False),
    ]

    return [
        Ticket(
            ticket_no=ticket_no,
            user=user,
            summary=summary,
            priority=priority,
            created_at=datetime.strptime(created, "%Y-%m-%d %H:%M"),
            category=category,
            resolved=resolved,
        )
        for ticket_no, user, summary, priority, created, category, resolved
        in raw_data
    ]


def remove_duplicates(tickets):
    seen = set()
    unique_tickets = []

    # Sorting first ensures the earliest duplicate is retained.
    for ticket in sorted(tickets, key=attrgetter("created_at", "ticket_no")):
        duplicate_key = (ticket.user.casefold(), ticket.summary.casefold())

        if duplicate_key not in seen:
            seen.add(duplicate_key)
            unique_tickets.append(ticket)

    return unique_tickets


def sort_tickets(tickets):
    # Priority descending, then creation time and ticket number ascending.
    return sorted(
        tickets,
        key=lambda ticket: (
            -ticket.priority,
            attrgetter("created_at", "ticket_no")(ticket),
        ),
    )


def sort_with_attrgetter(tickets):
    # Demonstrates attrgetter for ascending attribute-based sorting.
    return sorted(tickets, key=attrgetter("created_at", "ticket_no"))


def build_priority_queue(tickets):
    queue = []

    for ticket in tickets:
        heappush(
            queue,
            (
                -ticket.priority,
                ticket.created_at,
                ticket.ticket_no,
                ticket,
            ),
        )

    return queue


def serve_tickets(queue):
    served = []

    while queue:
        _, _, _, ticket = heappop(queue)
        served.append(ticket)

    return served


def ticket_statistics(tickets):
    category_counts = Counter(ticket.category for ticket in tickets)

    user_tickets = defaultdict(list)
    for ticket in tickets:
        user_tickets[ticket.user].append(ticket.ticket_no)

    return category_counts, user_tickets


class UnresolvedTicketIterator:
    def __init__(self, tickets):
        self.tickets = tickets
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.index < len(self.tickets):
            ticket = self.tickets[self.index]
            self.index += 1

            if not ticket.resolved:
                return ticket

        raise StopIteration


def display_tickets(title, tickets):
    print(f"\n{title}")
    for ticket in tickets:
        print(ticket)


def main():
    tickets = create_tickets()
    print(f"Original ticket count: {len(tickets)}")

    unique_tickets = remove_duplicates(tickets)
    print(f"After duplicate removal: {len(unique_tickets)}")
    print(f"Duplicates removed: {len(tickets) - len(unique_tickets)}")
    display_tickets("STEP 1 - UNIQUE TICKETS", unique_tickets)

    sorted_tickets = sort_tickets(unique_tickets)
    display_tickets("STEP 2 - SORTED TICKETS", sorted_tickets)

    attr_sorted = sort_with_attrgetter(unique_tickets)
    print("\nATTRGETTER SORT - FIRST FIVE")
    for ticket in attr_sorted[:5]:
        print(ticket)

    queue = build_priority_queue(unique_tickets)
    served_tickets = serve_tickets(queue)
    display_tickets("STEP 3 - PRIORITY QUEUE SERVICE ORDER", served_tickets)

    category_counts, user_tickets = ticket_statistics(unique_tickets)

    print("\nSTEP 4 - TICKETS PER CATEGORY")
    for category, count in sorted(category_counts.items()):
        print(f"{category:<12}: {count}")

    print("\nSTEP 4 - TICKETS PER USER")
    for user, ticket_numbers in sorted(user_tickets.items()):
        print(f"{user:<8}: {', '.join(ticket_numbers)}")

    print("\nSTEP 5 - UNRESOLVED TICKETS")
    unresolved = list(UnresolvedTicketIterator(unique_tickets))
    for ticket in unresolved:
        print(ticket)

    print(f"Unresolved ticket count: {len(unresolved)}")


if __name__ == "__main__":
    main()