# --------------------------------------------
# Program Name: Finding the Greatest Number
# Lesson Topic: Determining the Larger Value
# --------------------------------------------

# Ask the user to input two numerical values
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

# Check which number has the higher value
if first_number > second_number:
    print("The greater number is:", first_number)
elif second_number > first_number:
    print("The greater number is:", second_number)
else:
    # This runs when both numbers have the same value
    print("Both numbers have the same value.")
