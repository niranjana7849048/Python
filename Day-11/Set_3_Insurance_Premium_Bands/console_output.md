# Set 3 – Insurance Premium Bands
## Sample Console Output

All eight applicants passed batch validation.

INSURANCE PREMIUM REPORT
------------------------------------------------------------------------------------------
ID   Name        Age     BMI       Category       Loading %        Premium
------------------------------------------------------------------------------------------
1    Asha        25      20.20     Normal         0.00             5000.00
2    Bala        32      23.53     Normal         0.00             8500.00
3    Charan      28      27.76     Overweight     10.00            5500.00
4    Deepa       42      22.66     Normal         0.00             8500.00
5    Eshan       48      30.42     Obese          20.00           12000.00
6    Farah       35      24.80     Normal         0.00             7000.00
7    Gokul       55      25.47     Overweight     10.00           13200.00
8    Hema        22      17.58     Underweight    5.00             5250.00
------------------------------------------------------------------------------------------
Total applicants submitted: 8
Successfully processed: 8

TYPE CONVERSION TESTS
----------------------------------------
Conversion error: 'abc' is not a valid integer.
Input cannot be empty.
Converted age: 25
Invalid conversion result: None
Empty input result: None


## Batch Validation Example

If an applicant is ineligible, the batch stops at that applicant:

Applicant InvalidUser is ineligible. Batch processing stopped.


The loop `else` message is not displayed in this case because `break` terminates the loop.
