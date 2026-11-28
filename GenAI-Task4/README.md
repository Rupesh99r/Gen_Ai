# Python File Handling Tasks

This folder contains seven Python exercises demonstrating basic file operations, CSV-style text storage, parsing, and simple sales/product calculations.

## Files

| File                  | Description                                                                                                                            |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `task1.py`            | Initializes `sales_data.txt`, adds sales values, and counts the number of entries in the file.                                         |
| `task2.py`            | Reads the sales file using `read()`, `readline()`, and `readlines()`.                                                                  |
| `task3.py`            | Asks the user for a filename and prints its contents if it exists.                                                                     |
| `task4.py`            | Creates `discount_report.txt` from product prices and user-entered discount percentages, then calculates its average discounted price. |
| `task5.py`            | Writes comma-separated sales values to `sales_data_csv.txt`.                                                                           |
| `task6.py`            | Reads sales data and calculates total, highest, lowest, and average sales.                                                             |
| `task7.py`            | Collects three product names and prices from the user and saves them to `products.txt`.                                                |
| `sales_data.txt`      | Sales values stored one per line.                                                                                                      |
| `sales_data_csv.txt`  | Sales values stored in comma-separated format.                                                                                         |
| `products.txt`        | Product names and prices stored as pipe-separated records.                                                                             |
| `discount_report.txt` | Generated product, original-price, and discounted-price report.                                                                        |

## Requirements

- Python 3
- No external packages are required

## Running the Programs

Open a terminal in this folder and run any task:

```powershell
python task1.py
python task2.py
python task3.py
python task4.py
python task5.py
python task6.py
python task7.py
```

Run the scripts from this folder because they use relative file paths such as `sales_data.txt` and `products.txt`.

## Interactive Tasks

- `task3.py` prompts for a filename.
- `task4.py` prompts for a discount percentage for each product.
- `task7.py` prompts for three product names and their prices.

## Example: Sales Summary

```powershell
python task6.py
```

Example output:

```text
Total sales : 12180
Highest sales : 5000
Lowest sales : 450
Average sales :1522.50
```
