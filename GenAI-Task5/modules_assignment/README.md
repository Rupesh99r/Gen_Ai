# Python Modules and Packages Assignment

This project demonstrates how to create and use Python modules and packages. It includes mathematical utilities, string utilities, and a `shop_package` containing billing and discount functions.

## Project Structure

```text
modules_assignment/
├── main.py
├── Math_utils.py
├── string_utils.py
└── shop_package/
    ├── __init__.py
    ├── billing.py
    └── discount.py
```

## Features

### Math Utilities

The `Math_utils` module provides:

- `add(a, b)` - Adds two numbers.
- `subtract(a, b)` - Subtracts the second number from the first.
- `square(n)` - Returns the square of a number.

### String Utilities

The `string_utils` module provides:

- `capitalize_words(text)` - Capitalizes the first letter of each word.
- `reverse_string(text)` - Reverses a string.
- `word_count(text)` - Counts words separated by spaces.

### Shop Package

The `shop_package` package provides billing and discount helpers:

- `calculate_total(prices)` - Returns the sum of a list of prices.
- `apply_tax(amount)` - Adds 5% tax to an amount.
- `apply_discount(price, discount)` - Applies a percentage discount to a price.
- `flat_discount(price)` - Subtracts 50 from prices above 50.

## Requirements

- Python 3

## Run the Project

Open a terminal in this directory and run:

```bash
python main.py
```

## Example Output

```text
Square of 5 is 25
Addition of 10 and 5 is 15
Subtraction of 10 and 5 is 5
Square of 10 is 100
Capitalized string is Hello World
Reversed string is dlrow olleh
Word count is 2
Discounted price is 900.0
Total price is 600
Price with tax is 1050.0
Flat discounted price is 50
```
