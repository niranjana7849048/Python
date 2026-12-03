CUSTOMER MASTER DE-DUPLICATION

CUSTOMER RECORDS RECEIVED
Customer(name='Asha Kumar', email='asha@example.com', phone='******3210')
Customer(name='Asha Kumar', email='asha@example.com', phone='******3210')
Customer(name='Ravi Kumar', email='ravi@example.com', phone='******6780')
Customer(name='Meena Das', email='meena@example.com', phone='******6655')
Customer(name='Ravi Kumar', email='ravi@example.com', phone='******6780')

DUPLICATE REMOVAL
Records received: 5
Unique customers: 3
Duplicates removed: 2

UNIQUE CUSTOMER LIST
Asha Kumar (asha@example.com)
Meena Das (meena@example.com)
Ravi Kumar (ravi@example.com)

CLASS METHOD DEMONSTRATION
Kiran Raj (kiran@example.com)

STATIC METHOD DEMONSTRATION
Normalised email: test@example.com
Cleaned name: Kiran Raj

STRING HANDLING DEMONSTRATION
Original: '  NIRANJANA   KUMAR  '
Cleaned : niranjana kumar
First name: Niranjana
Last name : Kumar
Original phone: 9876543210
Masked phone  : ******3210

STRING IMMUTABILITY
Before: customer
After : client
Original unchanged: True
Original ID: <runtime-dependent>
Modified ID: <runtime-dependent>

STRING INTERNING
First ID : <runtime-dependent>
Second ID: <runtime-dependent>
Same object: True

VALUE OBJECT COMPARISON
Regular class : Asha Kumar (asha@example.com)
Frozen dataclass: FrozenCustomer(name='Asha Kumar', email='asha@example.com', phone='******3210')
NamedTuple    : CustomerTuple(name='Asha Kumar', email='ASHA@example.com', phone='9876543210')

MUTABILITY TEST
Frozen dataclass: modification rejected
NamedTuple: modification rejected

HASH TEST
Frozen dataclass hash: <runtime-dependent>
NamedTuple hash: <runtime-dependent>

MEMORY SIZE COMPARISON
Regular object shallow size: <runtime-dependent>
Regular object dictionary size: <runtime-dependent>
Frozen dataclass shallow size: <runtime-dependent>
NamedTuple shallow size: <runtime-dependent>

PROTOCOL DEMONSTRATION
Email sent to asha@example.com: Your CRM profile has been updated.
SMS sent to 9876543210: Your CRM profile has been updated.
```

Note: Object IDs, hash values, and memory sizes depend on the Python runtime and platform. The values above are intentionally not fixed.
