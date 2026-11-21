#Using the list from the task sheet
daily = [200, 150, 0, 400, 50, -1, 300]
total_sales = 0
#Performing the operation on list based on the conditions provided in the task sheet
for sales in daily:
    if sales==0:
        print("No sales today (0). Skipping...")
        continue
    if sales==-1:
        print("Corrupted data encountered (-1). Stopping processing.")
        break
    total_sales += sales
    print(f"Added {sales} | Running total: {total_sales}")
#printing the total sales
print(f"\nFinal Total Sales: {total_sales}")