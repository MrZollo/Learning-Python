# Print numbers from 1 to 15 with specific conditions
for num in range(1, 16):  # Loop from 1 to 15
    if num % 3 == 0 and num % 5 == 0:  # Check if divisible by both 3 and 5
        print("ThreeFive")
    elif num % 3 == 0:  # Check if divisible by 3
        print("Three")
    elif num % 5 == 0:  # Check if divisible by 5
        print("Five")
    else:
        print(num)  # Print the number if not divisible by 3 or 5
        