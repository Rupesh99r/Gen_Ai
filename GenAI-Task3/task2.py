#Creating a function 
def factorial(n):
    if n<0 :
        print("The number is negative please enter a number positive number")
        return;
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)
factorials = factorial(5)
print(factorials)
factorials = factorial(0)
print(factorials)
factorials = factorial(-3)
print(factorials)  