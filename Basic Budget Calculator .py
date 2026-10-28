while True:
    try:
        budget = float(input("How much money do you have?"))
        
        if budget <= 0:
            print("Please enter a value above 0")
            continue
        break
    except ValueError:
            print("Please enter a dollar value.")
    
count = 1

total_expenses = 0

Expenses = 0
    
while True:
    try: 
        Expenses = int(input("How many expenses do you have?"))

        if Expenses <= 0:
            print("please enter a value above 0")
            continue
        break 
    except ValueError:
        print("Please enter a whole number amount.")
        
            
expense = 0 

while count <= Expenses:
    try:
        expense = float(input(f"Enter the Expense {count} amount:"))

        if expense <= 0:
            print ("Expense amount must be greater than 0")
            continue
        
    except ValueError:
        print("Please enter a dollar value.")
        continue

    total_expenses = (total_expenses + expense)

    count = count + 1

    remaining = budget - total_expenses



print (f"Total amount spent: ${total_expenses:.2f}")

remaining = budget - total_expenses

print(f"Money remaining: ${remaining: .2f}")

if remaining > 0:
    
    print("Great, you are within the budget!")
    
elif remaining == 0:

    print("You've used you're entire budget!")
else:
    print("You are outside of the budget!")
