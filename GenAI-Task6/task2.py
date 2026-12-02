prices=[120,350,'abc',500,-200,800]
total = 0

for item in prices:
    try:
        # Raising custom exception
        if not isinstance(item, (int, float)) or isinstance(item, bool):
            raise TypeError("Price must be a number")
        if item < 0:
            raise ValueError("Negative price not allowed")

        total += item
        print(f"Added {item} | Running total: {total}")
    #Handling Error
    except TypeError as e:
        print(f"Skipping invalid item {item!r}: {e}")
    except ValueError as e:
        print(f"Skipping invalid item {item!r}: {e}")

print(f"\nFinal Total: {total}")