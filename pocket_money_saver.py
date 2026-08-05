print("===================================")
print("   SMART POCKET MONEY SAVER")
print("===================================")

goal = int(input("Enter your goal amount to be saved :- "))
total_savings = 0
week = 1
history = []

print(f"\nYour Saving Goal is ₹{goal}")

while total_savings < goal:

    print(f"\nWeek {week}")

    amount = float(input("Enter pocket money saved this week: ₹"))

    if amount < 0:
        print("Savings cannot be negative.")
        continue

    total_savings += amount
    history.append(amount)

    print(f"Total Savings = ₹{total_savings}")

    if total_savings < goal:

        remaining = goal - total_savings

        print(f"₹{remaining} more needed.")

        if remaining <= 100:
            print("Almost there! Keep Saving!")

        elif remaining <= 250:
            print("Great Progress!")

        else:
            print("Good Start!")

    week += 1

print("\n===================================")
print("Congratulations!")
print("You reached your savings goal.")
print("You can buy your video game!")
print("===================================")

extra = total_savings - goal

print(f"Goal: ₹{goal}")
print(f"Total Saved: ₹{total_savings}")
print(f"Extra Savings: ₹{extra}")

print("\nWeekly Savings History")

for i in range(len(history)):
    print(f"Week {i+1}: ₹{history[i]}")

print(f"\nWeeks Taken: {len(history)}")