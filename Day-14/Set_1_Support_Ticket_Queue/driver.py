from main import (
    create_tickets,
    remove_duplicates,
    sort_tickets,
    build_priority_queue,
    serve_tickets,
    ticket_statistics,
    UnresolvedTicketIterator,
)


def run_tests():
    tickets = create_tickets()
    assert len(tickets) == 30

    unique_tickets = remove_duplicates(tickets)
    assert len(unique_tickets) == 25

    duplicate_keys = [
        (ticket.user.casefold(), ticket.summary.casefold())
        for ticket in unique_tickets
    ]
    assert len(duplicate_keys) == len(set(duplicate_keys))

    sorted_tickets = sort_tickets(unique_tickets)
    assert sorted_tickets[0].priority == 5

    for previous, current in zip(sorted_tickets, sorted_tickets[1:]):
        assert previous.priority >= current.priority

    queue = build_priority_queue(unique_tickets)
    served = serve_tickets(queue)
    assert len(served) == 25

    priorities = [ticket.priority for ticket in served]
    assert priorities == sorted(priorities, reverse=True)

    category_counts, user_tickets = ticket_statistics(unique_tickets)
    assert sum(category_counts.values()) == 25
    assert sum(len(numbers) for numbers in user_tickets.values()) == 25

    unresolved = list(UnresolvedTicketIterator(unique_tickets))
    assert all(not ticket.resolved for ticket in unresolved)

    print("All Set 1 tests passed.")
    print(f"Input tickets: {len(tickets)}")
    print(f"Unique tickets: {len(unique_tickets)}")
    print(f"Duplicates removed: {len(tickets) - len(unique_tickets)}")
    print(f"Unresolved tickets: {len(unresolved)}")


if __name__ == "__main__":
    run_tests()