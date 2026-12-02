try:
    #Taking input from user
    num=float(input("Enter the numerator"))
    den=float(input("Enter the denominator"))
    result=num/den
    #Handling Error
except ValueError:
    print("Please enter a Integer")
except ZeroDivisionError:
    print("Please enter a non-zero number")
else:
    print(f"Result: {result}")
finally:
    print("Operation complete")