#Taking input 
filename=input("Enter the file name:")

file = None

try:
    file = open(filename, "r")
    for _ in range(3):
        line = file.readline()
        if not line:
            break
        print(line.rstrip("\n"))
#Handling Error
except FileNotFoundError:
    print("Error: File not found.")
except PermissionError:
    print("Error: Permission denied while trying to read the file.")
finally:
    if file is not None and not file.closed:
        file.close()
    print("File operation attempted.")