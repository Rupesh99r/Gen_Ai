#Checking whether it is valid or not
def check_age(age):
    if not (age > 0 and age<=120):
        raise ValueError("Age must be between 1 and 120")
    else:
        print("Valid age")
try:
    age = int(input("Enter age:"))
    check_age(age)
#Handling Error
except ValueError as e:
    print(f"{e}")
