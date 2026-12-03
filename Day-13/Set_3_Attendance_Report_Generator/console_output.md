# Sample Console Output

```text
                 PYTHON PROGRAMMING - ATTENDANCE REPORT
=================================================================
Learner ID     Learner Name           Present   Total Attendance
-----------------------------------------------------------------
L101           Asha                        18      20     90.00%
L102           Ravi                        16      20     80.00%
L103           Meena                       20      20    100.00%
L104           Kiran                       15      20     75.00%
=================================================================

DICTIONARY KEY DEMONSTRATION
Learner dictionary size: 2
Course dictionary size: 2
Learner with ID L101: Batch B
Course with ID CS101: Elective

ATTENDANCE LINE VALIDATION
Total lines: 8
Valid records: 4
Malformed lines: 4
L101 | Asha | 2024-03-01 | P
L102 | Ravi | 2024-03-01 | A
L103 | Meena | 2024-03-01 | P
L104 | Kiran | 2024-03-01 | P

MALFORMED LINE DETAILS
Line 5: L105|Arun|2024-03-01|X -> Status must be P or A.
Line 6: L106|Divya|2024/03/01|P -> Invalid date format.
Line 7: L107|Sam|2024-03-01 -> Expected four fields.
Line 8: L10A|John|2024-03-01|P -> Invalid learner ID.

IMMUTABLE ATTENDANCE RECORD
AttendanceRecord(learner_id='L101', learner_name='Asha', attendance_date=datetime.date(2024, 3, 1), status='P')
Modification rejected: AttendanceRecord is frozen.
```

The dictionary demonstration uses equality based on IDs. The second L101 learner replaces the first L101 value because both objects have the same hash and compare equal.
