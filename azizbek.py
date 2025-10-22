# beginner = 12.00
# intermediate = 15.00
# advanced = 18.00
# while True:
#     level = input("Enter class level: beginner, intermediate, or advanced\n(Type 'done' when finished registering) ")
#     if level == "done"
#        break
#     elif level 

print("=== Gym Class Registration System ===")

# Prices per class level
prices = {
    "beginner": 12.00,
    "intermediate": 15.00,
    "advanced": 18.00
}

total = 0

while True:
    level = input("Enter class level: beginner, intermediate, or advanced\n(Type 'done' when finished registering): ").lower()
    
    if level == "done":
        break
    elif level in prices:
        total += prices[level]
        print(f"Price: ${prices[level]:.2f}")
        print(f"Current total: ${total:.2f}\n")
    else:
        print("Invalid class level. Please enter beginner, intermediate, or advanced.\n")

# Apply discount if applicable
print("\n=== Registration Summary ===")
print(f"Subtotal: ${total:.2f}")

discount = 0
if total >= 60:
    discount = 10
    print(f"Multi-Class Discount: -${discount:.2f}")

final_total = total - discount
print(f"Total: ${final_total:.2f}")
print("Thank you for registering!")
