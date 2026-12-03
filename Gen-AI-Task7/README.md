# Python Inventory and Store Management

A simple command-line inventory management example built with Python classes. The program demonstrates object-oriented programming, custom operator behavior, and basic store inventory calculations.

## Features

- Create products with a name, price, and category
- Add products to a store inventory
- Remove products by name
- Display all products
- Calculate the total inventory value
- Display a store summary
- Combine the prices of two products using the `+` operator

## Project File

- [`task7.py`](task7.py) - Contains the `Product`, `Inventory`, and `Store` classes and an interactive example.

## Classes

### `Product`

Represents an individual product.

Attributes:

- `name`: Product name
- `price`: Product price
- `category`: Product category

The `+` operator is overloaded so that adding two `Product` objects returns the sum of their prices.

### `Inventory`

Stores a list of products and provides methods to add or remove products, calculate the total value, and display all products.

### `Store`

Represents a store and contains an `Inventory` object. It can collect product details from the user and display a summary.

## Requirements

- Python 3

No external libraries are required.

## How to Run

From this folder, run:

```bash
python task7.py
```

Enter a product name, price, and category for each of the three prompts.

## Example

```text
Enter product name: Laptop
Enter product price: 55000
Enter product category: Electronics

Enter product name: Mouse
Enter product price: 800
Enter product category: Accessories

Enter product name: Keyboard
Enter product price: 1500
Enter product category: Accessories

Product(Laptop, 55000.0, Electronics)
Product(Mouse, 800.0, Accessories)
Product(Keyboard, 1500.0, Accessories)

--- City Market Summary ---
Total items: 3
Total value: 57300.0

Combined price of 'Laptop' and 'Mouse': 55800.0
```
