from datetime import date

from main import (
    Learner,
    Course,
    AttendanceRecord,
    parse_attendance_lines,
    generate_attendance_report
)


def test_learner_equality():
    learner1 = Learner("L101", "Asha")
    learner2 = Learner("l101", "Asha Kumar")
    learner3 = Learner("L102", "Ravi")

    assert learner1 == learner2
    assert hash(learner1) == hash(learner2)
    assert learner1 != learner3

    learner_data = {
        learner1: "Batch A",
        learner2: "Batch B",
        learner3: "Batch C"
    }

    assert len(learner_data) == 2

    print("Learner equality and hashing tests passed.")
    print("Learner dictionary size:", len(learner_data))


def test_course_equality():
    course1 = Course("CS101", "Python Programming")
    course2 = Course("cs101", "Python Development")
    course3 = Course("CS102", "Database Systems")

    assert course1 == course2
    assert hash(course1) == hash(course2)
    assert course1 != course3

    course_data = {
        course1: "Core",
        course2: "Elective",
        course3: "Core"
    }

    assert len(course_data) == 2

    print("Course equality and hashing tests passed.")
    print("Course dictionary size:", len(course_data))


def test_learner_creation():
    learner = Learner.from_dict({
        "learner_id": "L105",
        "name": "  arun   kumar "
    })

    assert learner.learner_id == "L105"
    assert learner.name == "Arun Kumar"

    print("\nClass method test passed:", learner)


def test_learner_id_validation():
    assert Learner.is_valid_learner_id("L101")
    assert Learner.is_valid_learner_id("l101")
    assert not Learner.is_valid_learner_id("L10A")
    assert not Learner.is_valid_learner_id("101")

    print("Static method validation tests passed.")


def test_attendance_parsing():
    lines = [
        "L101|Asha|2024-03-01|P",
        "L102|Ravi|2024-03-01|A",
        "L103|Meena|2024/03/01|P",
        "L104|Kiran|2024-03-01|X",
        "L105|Arun|2024-03-01"
    ]

    valid, malformed = parse_attendance_lines(lines)

    assert len(valid) == 2
    assert len(malformed) == 3

    print("\nAttendance parsing tests passed.")
    print("Valid records:", len(valid))
    print("Malformed records:", len(malformed))


def test_frozen_record():
    record = AttendanceRecord(
        "L101",
        "Asha",
        date(2024, 3, 1),
        "P"
    )

    try:
        record.status = "A"
    except AttributeError:
        print("\nFrozen dataclass modification rejected.")


def test_report():
    learners = [
        Learner("L101", "Asha"),
        Learner("L102", "Ravi")
    ]

    course = Course("CS101", "Python Programming")

    attendance = {
        learners[0]: (18, 20),
        learners[1]: (16, 20)
    }

    print("\nREPORT TEST")
    generate_attendance_report(course, learners, attendance)


def main():
    print("ATTENDANCE REPORT GENERATOR TEST DRIVER")
    print("=" * 50)

    test_learner_equality()
    test_course_equality()
    test_learner_creation()
    test_learner_id_validation()
    test_attendance_parsing()
    test_frozen_record()
    test_report()

    print("\nAll tests completed.")


if __name__ == "__main__":
    main()