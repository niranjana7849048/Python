
from dataclasses import dataclass
from datetime import datetime
from functools import total_ordering
from heapq import heappush, heappop


MANDATORY_PREREQUISITES = frozenset({
    "Programming",
    "Mathematics",
})


@dataclass
class Registration:
    registration_id: str
    learner_id: str
    name: str
    course: str
    seniority: int
    registered_at: datetime
    score: int
    completed_courses: set[str]


def create_registrations():
    raw_data = [
        ("R001", "L101", "Asha", "Python", 3, "2026-11-01 09:00", 91,
         {"Programming", "Mathematics", "Statistics"}),
        ("R002", "L102", "Ravi", "Python", 2, "2026-11-01 09:05", 88,
         {"Programming", "Mathematics"}),
        ("R003", "L103", "Meena", "Python", 4, "2026-11-01 09:10", 95,
         {"Programming", "Mathematics"}),
        ("R004", "L101", "Asha", "Python", 3, "2026-11-01 09:20", 91,
         {"Programming", "Mathematics", "Statistics"}),

        ("R005", "L104", "Kiran", "Cloud", 4, "2026-11-01 09:00", 92,
         {"Programming", "Mathematics"}),
        ("R006", "L105", "Divya", "Cloud", 2, "2026-11-01 09:15", 89,
         {"Programming", "Mathematics"}),
        ("R007", "L106", "Arun", "Cloud", 3, "2026-11-01 09:10", 94,
         {"Programming"}),
        ("R008", "L104", "Kiran", "Cloud", 4, "2026-11-01 09:30", 92,
         {"Programming", "Mathematics"}),

        ("R009", "L107", "Sara", "Data Science", 3, "2026-11-01 09:02", 90,
         {"Programming", "Mathematics", "Statistics"}),
        ("R010", "L108", "Vijay", "Data Science", 2, "2026-11-01 09:04", 93,
         {"Programming", "Mathematics"}),
        ("R011", "L109", "Nila", "Data Science", 4, "2026-11-01 09:06", 96,
         {"Programming", "Mathematics", "Statistics"}),
        ("R012", "L110", "Omar", "Data Science", 1, "2026-11-01 09:08", 85,
         {"Programming"}),
        ("R013", "L111", "Zoya", "Data Science", 3, "2026-11-01 09:12", 91,
         {"Programming", "Mathematics"}),
        ("R014", "L107", "Sara", "Data Science", 3, "2026-11-01 09:20", 90,
         {"Programming", "Mathematics", "Statistics"}),
    ]

    return [
        Registration(
            registration_id=registration_id,
            learner_id=learner_id,
            name=name,
            course=course,
            seniority=seniority,
            registered_at=datetime.strptime(
                registered_at, "%Y-%m-%d %H:%M"
            ),
            score=score,
            completed_courses=completed_courses,
        )
        for (
            registration_id,
            learner_id,
            name,
            course,
            seniority,
            registered_at,
            score,
            completed_courses,
        ) in raw_data
    ]


def remove_duplicate_registrations(registrations):
    seen = set()
    unique = []

    # Sort first so the earliest registration is retained.
    ordered = sorted(
        registrations,
        key=lambda item: (item.registered_at, item.registration_id),
    )

    for registration in ordered:
        key = (
            registration.course.casefold(),
            registration.learner_id.casefold(),
        )

        if key not in seen:
            seen.add(key)
            unique.append(registration)

    return unique, len(registrations) - len(unique)


def check_eligibility(registration):
    return MANDATORY_PREREQUISITES.issubset(
        registration.completed_courses
    )


def build_waitlist(registrations):
    waitlist = []

    for registration in registrations:
        if not check_eligibility(registration):
            continue

        heappush(
            waitlist,
            (
                -registration.seniority,
                registration.registered_at,
                registration.learner_id,
                registration.registration_id,
                registration,
            ),
        )

    return waitlist


def promote_learners(registrations, seat_limits):
    waitlist = build_waitlist(registrations)

    roster = []
    remaining_waitlist = []

    while waitlist:
        item = heappop(waitlist)
        registration = item[-1]
        course = registration.course

        if seat_limits.get(course, 0) > 0:
            roster.append(registration)
            seat_limits[course] -= 1
        else:
            remaining_waitlist.append(registration)

    return roster, remaining_waitlist


def roster_sort_key(registration):
    return (
        registration.course.casefold(),
        -registration.score,
        registration.name.casefold(),
        registration.learner_id,
    )


@total_ordering
class ComparableRosterEntry:
    def __init__(self, registration):
        self.registration = registration

    def _key(self):
        return roster_sort_key(self.registration)

    def __eq__(self, other):
        if not isinstance(other, ComparableRosterEntry):
            return NotImplemented
        return self._key() == other._key()

    def __lt__(self, other):
        if not isinstance(other, ComparableRosterEntry):
            return NotImplemented
        return self._key() < other._key()

    def __str__(self):
        return format_registration(self.registration)


def format_registration(registration):
    return (
        f"{registration.course:<13} | "
        f"{registration.learner_id:<5} | "
        f"{registration.name:<8} | "
        f"{registration.score:>3}"
    )


def learner_batches(roster, batch_size=2):
    if batch_size <= 0:
        raise ValueError("Batch size must be greater than zero")

    for start in range(0, len(roster), batch_size):
        yield roster[start:start + batch_size]


def display_registrations(title, registrations):
    print(f"\n{title}")
    for registration in registrations:
        print(format_registration(registration))


def main():
    registrations = create_registrations()

    print("STEP 1 - REGISTRATION DATA")
    print(f"Total registrations: {len(registrations)}")

    unique, removed_count = remove_duplicate_registrations(registrations)

    print("\nSTEP 2 - DUPLICATE REMOVAL")
    print(f"Original registrations: {len(registrations)}")
    print(f"Unique registrations: {len(unique)}")
    print(f"Duplicate registrations removed: {removed_count}")

    print("\nSTEP 3 - ELIGIBILITY CHECK")
    eligible = [item for item in unique if check_eligibility(item)]
    ineligible = [item for item in unique if not check_eligibility(item)]

    print(f"Eligible registrations: {len(eligible)}")
    print(f"Ineligible registrations: {len(ineligible)}")

    for registration in ineligible:
        print(
            f"{registration.name} - {registration.course}: "
            "Missing mandatory prerequisite"
        )

    seat_limits = {
        "Python": 2,
        "Cloud": 2,
        "Data Science": 2,
    }

    print("\nSTEP 4 - WAITLIST PROMOTION")
    roster, remaining = promote_learners(unique, seat_limits)

    print(f"Promoted learners: {len(roster)}")
    display_registrations("PROMOTED ROSTER", roster)

    display_registrations("REMAINING WAITLIST", remaining)

    print("\nSTEP 5 - KEY FUNCTION SORTING")
    key_sorted = sorted(roster, key=roster_sort_key)
    display_registrations("SORTED ROSTER", key_sorted)

    print("\nSTEP 6 - TOTAL_ORDERING COMPARISON")
    comparable_entries = [
        ComparableRosterEntry(registration)
        for registration in roster
    ]

    comparison_sorted = sorted(comparable_entries)

    print("Comparator-style sorted roster:")
    for entry in comparison_sorted:
        print(entry)

    print("\nSTEP 7 - GENERATOR-BASED BATCHES")
    for batch_number, batch in enumerate(
        learner_batches(key_sorted, batch_size=2),
        start=1,
    ):
        print(f"Batch {batch_number}")
        for registration in batch:
            print(format_registration(registration))

    print("\nSTEP 8 - FROZENSET PREREQUISITES")
    print("Mandatory prerequisites:", sorted(MANDATORY_PREREQUISITES))

    for registration in unique:
        missing = MANDATORY_PREREQUISITES - registration.completed_courses
        status = "Eligible" if not missing else "Not eligible"

        print(
            f"{registration.name:<8} | {registration.course:<13} | "
            f"{status}"
        )


if __name__ == "__main__":
    main()
