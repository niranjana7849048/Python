
from main import (
    MANDATORY_PREREQUISITES,
    ComparableRosterEntry,
    check_eligibility,
    create_registrations,
    learner_batches,
    promote_learners,
    remove_duplicate_registrations,
    roster_sort_key,
)


def run_tests():
    registrations = create_registrations()

    assert len(registrations) == 14

    unique, removed_count = remove_duplicate_registrations(registrations)

    assert len(unique) == 11
    assert removed_count == 3

    keys = [
        (item.course.casefold(), item.learner_id.casefold())
        for item in unique
    ]
    assert len(keys) == len(set(keys))

    eligible = [item for item in unique if check_eligibility(item)]
    ineligible = [item for item in unique if not check_eligibility(item)]

    assert len(eligible) == 9
    assert len(ineligible) == 2

    seat_limits = {
        "Python": 2,
        "Cloud": 2,
        "Data Science": 2,
    }

    roster, remaining = promote_learners(unique, seat_limits)

    assert len(roster) == 6
    assert len(remaining) == 3

    promoted_by_course = {}
    for item in roster:
        promoted_by_course.setdefault(item.course, []).append(item)

    assert len(promoted_by_course["Python"]) == 2
    assert len(promoted_by_course["Cloud"]) == 2
    assert len(promoted_by_course["Data Science"]) == 2

    key_sorted = sorted(roster, key=roster_sort_key)

    comparable_sorted = sorted(
        ComparableRosterEntry(item) for item in roster
    )

    assert [
        entry.registration.learner_id for entry in comparable_sorted
    ] == [
        item.learner_id for item in key_sorted
    ]

    batches = list(learner_batches(key_sorted, batch_size=2))
    assert len(batches) == 3
    assert all(len(batch) == 2 for batch in batches)

    assert isinstance(MANDATORY_PREREQUISITES, frozenset)
    assert MANDATORY_PREREQUISITES == {
        "Programming",
        "Mathematics",
    }

    print("All Set 3 tests passed.")
    print(f"Input registrations: {len(registrations)}")
    print(f"Unique registrations: {len(unique)}")
    print(f"Duplicates removed: {removed_count}")
    print(f"Eligible registrations: {len(eligible)}")
    print(f"Ineligible registrations: {len(ineligible)}")
    print(f"Promoted learners: {len(roster)}")
    print(f"Remaining waitlist: {len(remaining)}")
    print(f"Generator batches: {len(batches)}")


if __name__ == "__main__":
    run_tests()
