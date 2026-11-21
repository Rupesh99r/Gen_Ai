# Python Programming Tasks

This folder contains beginner-friendly Python exercises covering input
validation, discount calculations, menu-driven programs, loops, and list
processing.

## Requirements

- Python 3.6 or newer
- No third-party libraries required

## Project Files

| File | Description |
| --- | --- |
| `task1.py` | Calculates a discount and tax for a user-entered order amount. |
| `task2.py` | Applies discounts to a predefined list of orders and reports the revenue summary. |
| `task3.py` | Provides an interactive menu for recording orders and viewing totals. |
| `task5.py` | Processes a sales list while handling zero sales and corrupted data. |

## Discount Rules

The programs use the following discount structure:

| Order Amount | Discount |
| --- | ---: |
| 2000 or more | 15% |
| 1500 to 1999.99 | 10% |
| 1000 to 1499.99 | 7% |
| Below 1000 | No discount |

## How to Run

Open a terminal in this folder and run any task with Python:

```bash
python task1.py
python task2.py
python task3.py
python task5.py
```

## Task Details

### Task 1: Order Amount and Tax

`task1.py` asks the user to enter an order amount. It validates that the value
is positive and numeric, applies the appropriate discount, adds 5% tax to the
discounted amount, and prints the subtotal, tax, and final total.

Example input:

```text
Enter the order amount: 2000
```

### Task 2: Order List Revenue Summary

`task2.py` processes the predefined orders `1200`, `2500`, `800`, `1750`,
and `3000`. It prints each order's discount and final amount, then displays:

- Total revenue after discounts
- Number of orders that received a discount

### Task 3: Interactive Order Menu

`task3.py` allows the user to add orders and review totals through a menu:

- `1` adds an order amount
- `2` shows all recorded orders and the total after discounts
- `q` exits the program

### Task 5: Sales Data Processing

`task5.py` processes the predefined sales list:

```python
[200, 150, 0, 400, 50, -1, 300]
```

The program:

- Skips `0` because it represents a day with no sales
- Stops at `-1` because it represents corrupted data
- Adds valid sales values to the running total
- Prints the final total sales
