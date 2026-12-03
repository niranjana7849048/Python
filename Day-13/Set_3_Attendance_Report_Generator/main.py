from dataclasses import dataclass
from datetime import date


class Learner:
    def __init__(self, learner_id: str, name: str):
        if not self.is_valid_learner_id(learner_id):
            raise ValueError("Invalid learner ID.")

        if not name.strip():
            raise ValueError("Learner name cannot be empty.")

        self.learner_id = learner_id.strip().upper()
        self.name = " ".join(name.strip().split()).title()

    def __eq__(self, other):
        if not isinstance(other, Learner):
            return NotImplemented

        return self.learner_id == other.learner_id

    def __hash__(self):
        return hash(self.learner_id)

    def __repr__(self):
        return (
            f"Learner(learner_id={self.learner_id!r}, "
            f"name={self.name!r})"
        )

    @staticmethod
    def is_valid_learner_id(learner_id: str) -> bool:
        learner_id = learner_id.strip().upper()

        return (
            len(learner_id) == 4
            and learner_id.startswith("L")
            and learner_id[1:].isdigit()
        )

    @classmethod
    def from_dict(cls, data: dict):
        required_fields = {"learner_id", "name"}

        if not required_fields.issubset(data):
            raise ValueError("Dictionary must contain learner_id and name.")

        return cls(
            data["learner_id"],
            data["name"]
        )

    def __str__(self):
        return f"{self.learner_id} - {self.name}"


class Course:
    def __init__(self, course_id: str, course_name: str):
        if not course_id.strip():
            raise ValueError("Course ID cannot be empty.")

        if not course_name.strip():
            raise ValueError("Course name cannot be empty.")

        self.course_id = course_id.strip().upper()
        self.course_name = " ".join(
            course_name.strip().split()
        ).title()

    def __eq__(self, other):
        if not isinstance(other, Course):
            return NotImplemented

        return self.course_id == other.course_id

    def __hash__(self):
        return hash(self.course_id)

    def __repr__(self):
        return (
            f"Course(course_id={self.course_id!r}, "
            f"course_name={self.course_name!r})"
        )

    def __str__(self):
        return f"{self.course_id} - {self.course_name}"


@dataclass(frozen=True)
class AttendanceRecord:
    learner_id: str
    learner_name: str
    attendance_date: date
    status: str

    def __post_init__(self):
        if not Learner.is_valid_learner_id(self.learner_id):
            raise ValueError("Invalid learner ID.")

        if not self.learner_name.strip():
            raise ValueError("Learner name cannot be empty.")

        if self.status not in {"P", "A"}:
            raise ValueError("Status must be P or A.")


def parse_attendance_lines(lines: list[str]):
    valid_records = []
    malformed_lines = []

    for line_number, line in enumerate(lines, start=1):
        parts = line.strip().split("|")

        if len(parts) != 4:
            malformed_lines.append(
                (line_number, line, "Expected four fields.")
            )
            continue

        learner_id, name, date_text, status = (
            part.strip() for part in parts
        )

        if not Learner.is_valid_learner_id(learner_id):
            malformed_lines.append(
                (line_number, line, "Invalid learner ID.")
            )
            continue

        if not name:
            malformed_lines.append(
                (line_number, line, "Learner name is missing.")
            )
            continue

        if status not in {"P", "A"}:
            malformed_lines.append(
                (line_number, line, "Status must be P or A.")
            )
            continue

        try:
            attendance_date = date.fromisoformat(date_text)
        except ValueError:
            malformed_lines.append(
                (line_number, line, "Invalid date format.")
            )
            continue

        valid_records.append(
            AttendanceRecord(
                learner_id.upper(),
                name,
                attendance_date,
                status
            )
        )

    return valid_records, malformed_lines


def generate_attendance_report(
    course: Course,
    learners: list[Learner],
    attendance: dict[Learner, tuple[int, int]]
):
    title = f"{course.course_name} - ATTENDANCE REPORT"

    print("\n" + title.center(65))
    print("=" * 65)

    header = (
        "Learner ID".ljust(15)
        + "Learner Name".ljust(22)
        + "Present".rjust(9)
        + "Total".rjust(8)
        + "Attendance".rjust(11)
    )

    print(header)
    print("-" * 65)

    for learner in learners:
        present, total = attendance.get(learner, (0, 0))

        percentage = (
            present / total * 100 if total > 0 else 0.0
        )

        row = (
            learner.learner_id.ljust(15)
            + learner.name.ljust(22)
            + str(present).rjust(9)
            + str(total).rjust(8)
            + "{:>10.2f}%".format(percentage)
        )

        print(row)

    print("=" * 65)


def demonstrate_dictionary_keys():
    learner1 = Learner("L101", "Asha")
    learner2 = Learner("L101", "Asha Kumar")
    learner3 = Learner("L102", "Ravi")

    course1 = Course("CS101", "Python Programming")
    course2 = Course("CS101", "Python Development")
    course3 = Course("CS102", "Database Systems")

    learner_data = {
        learner1: "Batch A",
        learner2: "Batch B",
        learner3: "Batch C"
    }

    course_data = {
        course1: "Core",
        course2: "Elective",
        course3: "Core"
    }

    print("\nDICTIONARY KEY DEMONSTRATION")
    print("Learner dictionary size:", len(learner_data))
    print("Course dictionary size:", len(course_data))
    print("Learner with ID L101:", learner_data[learner1])
    print("Course with ID CS101:", course_data[course1])


def demonstrate_immutable_record():
    record = AttendanceRecord(
        "L101",
        "Asha",
        date(2024, 3, 1),
        "P"
    )

    print("\nIMMUTABLE ATTENDANCE RECORD")
    print(record)

    try:
        record.status = "A"
    except AttributeError:
        print("Modification rejected: AttendanceRecord is frozen.")


def main():
    learners = [
        Learner("L101", "Asha"),
        Learner("L102", "Ravi"),
        Learner("L103", "Meena"),
        Learner("L104", "Kiran")
    ]

    course = Course("CS101", "Python Programming")

    attendance = {
        learners[0]: (18, 20),
        learners[1]: (16, 20),
        learners[2]: (20, 20),
        learners[3]: (15, 20)
    }

    generate_attendance_report(
        course,
        learners,
        attendance
    )

    demonstrate_dictionary_keys()

    raw_lines = [
        "L101|Asha|2024-03-01|P",
        "L102|Ravi|2024-03-01|A",
        "L103|Meena|2024-03-01|P",
        "L104|Kiran|2024-03-01|P",
        "L105|Arun|2024-03-01|X",
        "L106|Divya|2024/03/01|P",
        "L107|Sam|2024-03-01",
        "L10A|John|2024-03-01|P"
    ]

    print("\nATTENDANCE LINE VALIDATION")
    records, malformed = parse_attendance_lines(raw_lines)

    print("Total lines:", len(raw_lines))
    print("Valid records:", len(records))
    print("Malformed lines:", len(malformed))

    for record in records:
        print(
            f"{record.learner_id} | "
            f"{record.learner_name} | "
            f"{record.attendance_date} | "
            f"{record.status}"
        )

    print("\nMALFORMED LINE DETAILS")

    for line_number, line, reason in malformed:
        print(f"Line {line_number}: {line} -> {reason}")

    demonstrate_immutable_record()


if __name__ == "__main__":
    main()