# Writing to a file  
name = input("Enter your name: ")  
age = input("Enter your age: ")  

file = open('user_info.txt', 'w')  
file.write("Name: " + name + "\n")  
file.write("Age: " + age + "\n")  
file.close()  

# Reading from the file  
file = open('user_info.txt', 'r')  
content = file.read()  
file.close()  

print("\nContent of user_info.txt:")  
print(content)

"""import datetime  

# Appending the current date and time to the file  
file = open('user_info.txt', 'a')  
current_time = datetime.datetime.now()  
file.write("Date and Time: " + str(current_time) + "\n")  
file.close()  

# Reading and displaying the updated content of the file  
file = open('user_info.txt', 'r')  
content = file.read()  
file.close()  

print("\nUpdated content of user_info.txt:")  
print(content)"""

"""import os  

# Get the current working directory  
current_dir = os.getcwd()  

# List all files and directories  
print("Content of the directory: " + current_dir)  
for item in os.listdir(current_dir):  
    print(item)"""
    
"""import os  

# Get the current working directory  
current_dir = os.getcwd()  

# List all files and directories  
print("Content of the directory: " + current_dir)  
for item in os.listdir(current_dir):  
    if os.path.isfile(item):
        print(item)"""
        
"""import os  

# Get the current working directory  
current_dir = os.getcwd()  

# List only directories  
print("Directories in the directory: " + current_dir)  
for item in os.listdir(current_dir):  
    if os.path.isdir(item):  
        print(item)"""

"""import os  

# Get the current working directory  
current_dir = os.getcwd()  

# List files with their sizes  
print("Files and their sizes in the directory: " + current_dir)  
for item in os.listdir(current_dir):  
    if os.path.isfile(item):  
        size = os.path.getsize(item)  
        print(item + " - Size: " + str(size) + " bytes")"""