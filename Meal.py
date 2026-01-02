# Restaurant Meal Calculator
# This program calculates tip, tax, and total for a meal

# Step 1: Get the food charge from the user
food_charge = float(input("Enter the charge for the food: $"))

# Step 2: Calculate the tip (18% of food charge)
tip = food_charge * 0.18

# Step 3: Calculate the sales tax (7% of food charge)
sales_tax = food_charge * 0.07

# Step 4: Calculate the total amount
total = food_charge + tip + sales_tax

# Step 5: Display the results
print(f"\nFood Charge: ${food_charge:.2f}")
print(f"Tip (18%):   ${tip:.2f}")
print(f"Sales Tax (7%): ${sales_tax:.2f}")
print(f"Total:       ${total:.2f}")

# End of program