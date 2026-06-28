# Python program to calculate age in 2025 and BMI

def calculate_age(birth_year):
    """Calculate age in the year 2025."""
    target_year = 2025
    return target_year - birth_year

def calculate_bmi(height):
    """Calculate BMI using the formula: BMI = 70 / (height * height)."""
    return 70 / (height * height)

# User input for birth year and height
birth_year = int(input("Enter your birth year: "))
height = float(input("Enter your height in meters: "))

# Calculate age and BMI
age_in_2025 = calculate_age(birth_year)
bmi = calculate_bmi(height)

# Display results
print(f"\nYour age in 2025 will be: {age_in_2025} years")
print(f"Your BMI is: {bmi:.2f}")
