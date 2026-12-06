# python-pos-system
A Python-based point-of-sale system that simulates retail transactions, processes customer orders, calculates discounts and sales tax, and automatically generates itemized receipts using file handling.

# Dairy King | Python Point-of-Sale System

## Project Overview

Dairy King is a command-line point-of-sale (POS) system developed using Python to simulate the daily transaction process of an ice cream shop. The program allows cashiers to enter customer orders, calculate product costs, apply coupon discounts, calculate sales tax, and automatically generate personalized, itemized receipts.

This project was independently developed as a final programming project in December 2025.

## Project Objectives

- Simulate a real-world retail transaction system.
- Automate order processing and financial calculations.
- Apply modular programming techniques.
- Generate and store customer receipts using Python file handling.

## Tools & Technologies

- Python
- Procedural Programming
- File Handling
- Command-Line Interface (CLI)

## Product Catalog

| Product | Unit Price |
|---|---:|
| Sundae | $5.00 |
| Blizzard | $4.25 |
| Ice Cream Cone | $2.50 |
| Water | $0.75 |
| Coffee | $1.25 |

## Key Features

- Cashier and customer identification
- Interactive food and beverage ordering
- Automated subtotal calculations
- $5 coupon discount processing
- 6% sales tax calculation
- Personalized receipt generation
- Itemized transaction summaries
- Automated text file creation

## Program Workflow

1. Collect cashier and customer information.
2. Record food and beverage quantities.
3. Determine whether the customer has a coupon.
4. Calculate the subtotal, applicable discount, sales tax, and final cost.
5. Generate an itemized receipt.
6. Save the receipt as a text file using the customer's last name.

## Program Workflow

```mermaid
flowchart TD
    A([Start Program]) --> B[Enter Cashier and Customer Information]
    B --> C[Collect Food Orders]
    C --> D[Collect Beverage Orders]
    D --> E{Customer Has Coupon?}
    E -->|Yes| F[Apply $5 Discount]
    E -->|No| G[Calculate Without Discount]
    F --> H[Calculate 6% Sales Tax]
    G --> H
    H --> I[Calculate Final Cost]
    I --> J[Generate Itemized Receipt]
    J --> K[Save Receipt as TXT File]
    K --> L([End Program])
```
## Sample Receipt

The following receipt demonstrates the program's ability to process customer orders, calculate discounts and sales tax, and generate itemized transaction records.

[View Sample Receipt](sample_receipt.txt)


## How to Run

1. Download or clone this repository.
2. Ensure Python 3 is installed.
3. Open a terminal in the project directory.
4. Run the following command:

   `python finalprogram.py`

5. Follow the prompts to complete a customer transaction. Enter uppercase Y or N when asked about a coupon.

No external Python libraries are required.

## Technical Skills Demonstrated

- Function development
- Modular programming
- Conditional statements
- Constants and variables
- Function parameters and return values
- Arithmetic operations
- String formatting
- File input/output
- User interaction
- Business process automation

## Future Improvements

- Implement input validation and exception handling.
- Enforce minimum purchase requirements for coupons.
- Support multiple customer transactions.
- Implement inventory tracking.
- Prevent existing receipts from being overwritten.
- Develop a graphical user interface.
- Integrate a database for transaction history.


GitHub: https://github.com/c5mryn
