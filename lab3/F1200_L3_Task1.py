with open("lab3.txt", "w") as output_files:
    multiples_lines = [
        "Python File Handling\n",
        "Learning file methods in Python\n",
        "Practicing file operations with exceptions with exception handling\n",
    ]
    output_files.writelines(multiples_lines)

try:
    with open("lab3.txt", "r") as f:
        print(f"File is readable: {f.readable()}")
        f.seek(0)
        print(f.readline())  
        f.seek(0)  
        print(f.readlines())  
        print(f"Current file pointer position: {f.tell()}")  
except FileNotFoundError as e:
    print(f"FileNotFoundError: {e}")
except IOError as e:
    print(f"IOError: {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")