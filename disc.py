# # ==============================================
# # Discount Calculator for a Shopping Store
# # Concepts: input(), if-elif-else, float(), f-string, arithmetic operations
# # ==============================================

# # Get user input
# bill_amount = float(input("Enter your total bill amount (₹): "))

# # Apply discount based on bill amount
# if bill_amount >= 5000:
#     discount_rate = 20
# elif bill_amount >= 3000:
#     discount_rate = 10
# elif bill_amount >= 1000:
#     discount_rate = 5
# else:
#     discount_rate = 0

# # Calculate discount and final amount
# discount_amount = (discount_rate / 100) * bill_amount
# final_amount = bill_amount - discount_amount

# # Display formatted result
# print("\n========== BILL SUMMARY ==========")
# print(f"Total Bill Amount : ₹{bill_amount:.2f}")
# print(f"Discount Applied  : ₹{discount_amount:.2f} ({discount_rate}%)")
# print(f"Final Bill Amount : ₹{final_amount:.2f}")
# print("==================================")

# Rock Paper Scissors Game
# ==============================================
# Rock, Paper, Scissors Game
# Concepts: input(), random.choice(), if-elif-else, strings, f-string
# ==============================================

import random  # to let the computer make a random choice

# Available choices
choices = ["rock", "paper", "scissors"]

# Get user's choice
user_choice = input("Enter your choice (rock, paper, scissors): ").lower()

# Computer randomly selects a choice
computer_choice = random.choice(choices)

# Display computer's choice
print(f"Computer chose: {computer_choice}")

# Determine the winner
if user_choice == computer_choice:
    print("It's a tie!")
elif (user_choice == "rock" and computer_choice == "scissors") \
        or (user_choice == "scissors" and computer_choice == "paper") \
        or (user_choice == "paper" and computer_choice == "rock"):
    print("You Win!")
elif user_choice in choices:
    print("You Lose!")
else:
    print("Invalid choice! Please choose rock, paper, or scissors.")

