# Take a string input from the user
user_string = input("Enter a string: ")

# Convert the string into an ordered list of characters
ordered_list = list(user_string)  # List preserves the order of characters

# Convert the string into an unordered set of characters
unordered_set = set(user_string)  # Set removes duplicates and is unordered

# Ask the user to enter a character X
char_x = input("Enter a character to check: ")

# Check if X exists in both the ordered list and the unordered set
exists_in_list = char_x in ordered_list
exists_in_set = char_x in unordered_set

# Print the ordered list, unordered set, and whether X exists in each structure
print("Ordered list of characters:", ordered_list)
print("Unordered set of characters:", unordered_set)
print(f"Does '{char_x}' exist in the ordered list? {exists_in_list}")
print(f"Does '{char_x}' exist in the unordered set? {exists_in_set}")
