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