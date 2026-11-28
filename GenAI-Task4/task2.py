# Reading data using read
with open("sales_data.txt",'r') as file:
    print("Reading the file using read:")
    print(file.read().strip())
    
# reading data using readline
with open("Sales_data.txt",'r') as file:
    print("Reading the file using readline:")
    print(file.readline().strip())

#reading data using readlines
with open("Sales_data.txt",'r') as file:
    lines=file.readlines()
    split_line=[int(line.strip()) for line in lines]
    print("Reading the file using readlines:")
    print(split_line)
    