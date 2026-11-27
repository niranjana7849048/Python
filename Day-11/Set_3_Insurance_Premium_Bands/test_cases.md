# Set 3 – Insurance Premium Bands
## Test Cases and Expected Results

### Eight Applicant Tests

| ID | Applicant | Age | BMI | Policy Term | Expected Result |
|---|---|---:|---:|---:|---|
| 1 | Asha | 25 | 20.20 | 10 | Eligible |
| 2 | Bala | 32 | 23.53 | 15 | Eligible |
| 3 | Charan | 28 | 27.76 | 10 | Eligible |
| 4 | Deepa | 42 | 22.66 | 15 | Eligible |
| 5 | Eshan | 48 | 30.42 | 10 | Eligible |
| 6 | Farah | 35 | 24.80 | 5 | Eligible |
| 7 | Gokul | 55 | 25.47 | 15 | Eligible |
| 8 | Hema | 22 | 17.58 | 5 | Eligible |

### BMI Classification Tests

| BMI | Classification | Loading |
|---:|---|---:|
| Below 18.5 | Underweight | 5% |
| 18.5–24.9 | Normal | 0% |
| Above 24.9 and below 30 | Overweight | 10% |
| 30–35 | Obese | 20% |
| Above 35 | Ineligible | 30% classification, but validation rejects |

### Age and Policy Term Tests

| Age | Policy Term | Expected Base Premium |
|---:|---:|---:|
| 25 | 10 | 5,000 |
| 25 | 15 | 6,500 |
| 35 | 10 | 7,000 |
| 35 | 15 | 8,500 |
| 50 | 10 | 10,000 |
| 50 | 15 | 12,000 |
| 17 | 10 | Ineligible |
| 61 | 10 | Ineligible |
| 30 | 7 | Invalid policy term |

### Type Conversion Tests

| Input | Expected Result |
|---|---|
| `"25"` | Integer 25 |
| `"abc"` | Conversion error |
| `""` | Empty input error |
| `"40"` | Integer 40 |

### Batch Validation Tests

- Eight valid applicants: all are processed and the loop `else` message is displayed.
- An ineligible applicant: processing stops immediately using `break`.
- The loop `else` block does not execute when `break` occurs.

### Formula

BMI:

`BMI = Weight (kg) / Height (m)²`

Final premium:

`Final Premium = Base Premium × (1 + Loading Percentage / 100)`

The premium calculation uses arithmetic operators. Comparison and logical operators are used in eligibility checks.
