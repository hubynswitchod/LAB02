# The goal of this lab is to Convert minutes into hours and minutes

# First step is to ger the users input and to define what the total minutes varible means based off that input

total_minutes = int(input("Enter the total number of minutes: "))

# For this second step when want to define the total number of hours and minutes variables and to establish a formula
hours = total_minutes // 60
minutes = total_minutes % 60

# FOr th final step of this home work assignment we want to display the full result

print(f"{total_minutes} minutes is equal to {hours} hours and {minutes} minutes.")
