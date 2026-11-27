# Set 1 – Loan Eligibility Engine
## Test Cases and Expected Results

| ID | Applicant | Test Condition | Expected Result |
|---|---|---|---|
| 1 | Asha | Valid applicant, credit score 780 | Approved – Preferred Loan |
| 2 | Bala | Negative age | Invalid – Skipped |
| 3 | Charan | Zero monthly income | Invalid – Skipped |
| 4 | Deepa | Credit score 950 | Invalid – Skipped |
| 5 | Eshan | Age below 21 | Rejected |
| 6 | Farah | Valid applicant, credit score 680 | Approved – Basic Loan |
| 7 | Gokul | More than 2 existing loans | Rejected |
| 8 | Hema | Credit score below 650 | Rejected |
| 9 | Ishan | Total EMI exceeds 40% of income | Rejected |
| 10 | Jaya | Valid applicant, credit score 820 | Approved – Premium Loan |

## Additional Edge Cases

| Test | Input | Expected Result |
|---|---|---|
| Zero income | Monthly income = 0 | Invalid applicant |
| Negative age | Age = -5 | Invalid applicant |
| Age boundary | Age = 21 | Passes age condition |
| Age boundary | Age = 60 | Passes age condition |
| Credit boundary | Credit score = 650 | Passes credit condition |
| Credit boundary | Credit score = 900 | Valid credit score |
| EMI boundary | Total EMI = 40% of income | Passes EMI condition |
| Too many loans | Existing loans = 3 | Rejected |

## Expected Processing Behaviour

- Invalid records are skipped using `continue`.
- Rejected valid records are included in the decision table.
- Processing stops when three approvals are reached.
- The loop's `else` message appears only when the loop completes without `break`.
