# Python Exception Handling Exercises

This project contains five Python exercises demonstrating common exception-handling concepts, including `try`, `except`, `else`, `finally`, custom exceptions, invalid input, negative values, and file I/O errors.

## Tasks

| File       | Description                                                                                                                      |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `task1.py` | Divides two numbers entered by the user. Handles invalid numeric input and division by zero.                                     |
| `task2.py` | Calculates a total from a list of prices. Skips non-numeric values and negative prices.                                          |
| `task3.py` | Validates an age entered by the user and raises an error outside the range of 1 to 120.                                          |
| `task4.py` | Opens a file and prints up to three lines. Handles missing files and permission errors.                                          |
| `task5.py` | Builds a shopping cart by accepting prices until `q` is entered. Handles invalid and negative prices and prints the final total. |

## Requirements

- Python 3

No external libraries are required.

## Running the Programs

Open a terminal in the project folder and run a task with Python:

```powershell
python task1.py
python task2.py
python task3.py
python task4.py
python task5.py
```

Enter values when prompted.

### Task 5 Example

```text
Enter price: 120
Added 120.00 to cart.
Enter price: 350
Added 350.00 to cart.
Enter price: q
Total items: 2
Total bill: 470.00
```
