# Get input from user
current_time = int(input("What is the current time (in hours)? "))
hours_to_wait = int(input("How many hours to wait for the alarm? "))

# Calculate alarm time using modulo
alarm_time = (current_time + hours_to_wait) % 24

# Display the result
print("The alarm will go off at:", alarm_time)