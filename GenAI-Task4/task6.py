import os
# Taking input form the input file name
file_name=input("Enter the file name to read the data:").strip()
#Checking the file is present or not
if os.path.exists(file_name):
    with open(file_name,'r') as file:
        print("Content in the file:")
        print(file.read().strip())
        
else:
    print("File not found. Please check the filename.")