output_file = open("hello.txt", "w")

output_file.writelines("This is my first file.")  
output_file.close()  

output_file = open("hello.txt", "w")  
lines_to_write = [  
    "This is my file.",  
    "\nThere are many like it,",  
    "\nbut this one is mine.",  
]  
output_file.writelines(lines_to_write)  
output_file.close()  

input_file = open("hello.txt", "r")  
print(input_file.readlines())  
input_file.close()  

input_file = open("hello.txt", "r")  
for line in input_file.readlines():  
    print(line)  

input_file.close()  

path = r"C:/Users/zulha/OneDrive/Desktop/Coding/phyton/hello.txt"

"""import os
path = "C:/Users/zulha/OneDrive/Desktop/Coding/phyton"
os.mkdir(os.path.join(path, "C4"))"""

"""import os
path = "C:/Users/zulha/OneDrive/Desktop/Coding/phyton"
os.rmdir(os.path.join(path, "C4"))"""

import os
path = "C:/Users/zulha/OneDrive/Desktop/Coding/phyton"
files_and_folders = os.listdir(path)
print(files_and_folders)

print("Current working directory: ", os.getcwd())