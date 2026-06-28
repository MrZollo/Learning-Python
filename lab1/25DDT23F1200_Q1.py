# Prompt the user to enter their age, height, and marital status
age = input("Enter your age: ")  # User enters age as a string
height = input("Enter your height in cm: ")  # User enters height as a string
marital_status = input("Enter your marital status (single/married/widowed): ")  # User enters marital status as a string

# Convert age and height to numbers
age = int(age)  # Convert age from string to integer
height = float(height)  # Convert height from string to float

# Print the type of each variable to check
print("\nType of age:", type(age))  
print("Type of height:", type(height))  
print("Type of marital_status:", type(marital_status))  

# Display the collected data
print("\nYou entered:")
print("Age:", age)
print("Height:", height, "cm")
print("Marital Status:", marital_status)
