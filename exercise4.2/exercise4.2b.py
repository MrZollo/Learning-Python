"""try:  
    # Writing to a file  
    name = input("Enter your name: ")  
    age = input("Enter your age: ")  

    file = open('user_info.txt', 'w')  # Manually opening the file  
    try:  
        file.write("Name: " + name + "\n")  
        file.write("Age: " + age + "\n")  
    except Exception as e:  
        print(f"An error occurred while writing to the file: {e}")  
    finally:  
        file.close()  # Manually closing the file  

except Exception as e:  
    print(f"An error occurred: {e}")  

try:  
    # Reading from the file  
    file = open('user_info.txt', 'r')  # Manually opening the file  
    try:  
        content = file.read()  
        print("\nContent of user_info.txt:")  
        print(content)  
    except Exception as e:  
        print(f"An error occurred while reading the file: {e}")  
    finally:  
        file.close()  # Manually closing the file  

except FileNotFoundError:  
    print("The file 'user_info.txt' was not found.")  

except Exception as e:  
    print(f"An error occurred: {e}")"""
    
    
"""import datetime  

try:  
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
    print(content)  

except Exception as e:  
    print("An error occurred:", e)"""
    
"""import os  

try:  
    # Get the current working directory  
    current_dir = os.getcwd()  
    print("Content of the directory: " + current_dir)  

    # List all files and directories  
    items = os.listdir(current_dir)  
    for item in items:  
        print(item)  

except OSError as e:  
    print(f"An OS error occurred: {e}")  

except Exception as e:  
    print(f"An unexpected error occurred: {e}")"""
    
"""import os  

try:
    # Get the current working directory  
    current_dir = os.getcwd()  

    # List all files and directories  
    print("Content of the directory: " + current_dir)  
    for item in os.listdir(current_dir):  
        if os.path.isfile(item):
            print(item)
           
except FileNotFoundError as e:
    print(f"Error: The directory was not found. {e}")
    
except PermissionError as e:
    print(f"Error: You do not have permission to access this directory. {e}")
    
except Exception as e:
    print(f"An unexpected error occurred: {e}")"""
   
    
"""import os  

try:
    # Get the current working directory  
    current_dir = os.getcwd()  

    # List only directories  
    print("Directories in the directory: " + current_dir)  
    for item in os.listdir(current_dir):  
        if os.path.isdir(item):  
            print(item)

except FileNotFoundError as e:
    print(f"Error: The directory was not found. {e}")
    
except PermissionError as e:
    print(f"Error: You do not have permission to access this directory. {e}")
    
except Exception as e:
    print(f"An unexpected error occurred: {e}")"""
    
import os  

# Get the current working directory  
try:  
    current_dir = os.getcwd()  
except Exception as e:  
    print(f"Error getting current directory: {e}")  
    current_dir = None  

if current_dir:  
    # List files with their sizes  
    print("Files and their sizes in the directory: " + current_dir)  
    try:  
        for item in os.listdir(current_dir):  
            item_path = os.path.join(current_dir, item)  # Full path to item  
            if os.path.isfile(item_path):  
                try:  
                    size = os.path.getsize(item_path)  
                    print(item + " - Size: " + str(size) + " bytes")  
                except Exception as e:  
                    print(f"Error getting size for {item}: {e}")  
    except Exception as e:  
        print(f"Error listing directory contents: {e}")