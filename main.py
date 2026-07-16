import json
income = []
expenses = []
try:
     with open("transactions.json","r") as file:
          data = json.load(file)
          income = data["income"]
          expenses = data["expenses"]
except:
     print("File not Found!!!")
     income = []
     expenses = []
          
while True:
        print("""========== Expense Tracker ==========
            1. Add Income
            2. Add Expense
            3. View All Transactions
            4. Search Transactions
            5. Delete Transaction
            6. Financial Summary
            7. Exit""")
        # Add income
        choice = int(input("Enter the Choice: "))
        if choice == 1:
            amount = int(input("Enter the Amount:" ))
            category = str(input("Enter the Category: "))
            description = str(input("Enter the Description: "))
            transaction = {
                      "amount" : amount,
                      "category" : category,
                      "description" : description,
                      "type" : "Income"
                 }
            income.append(transaction)
            data = {
                        "income": income,
                        "expenses": expenses
                        }
            with open("transactions.json","w") as file:
                 data = json.dump(data, file)
        # Add Expense
        elif choice == 2:
            amount = int(input("Enter the Amount:" ))
            category = str(input("Enter the Category: "))
            description = str(input("Enter the Description: "))
            transaction = {
                        "amount" : amount,
                        "category" : category,
                        "description" : description,
                        "type" : "Expense"
            
                             }
            expenses.append(transaction)
            data = {
                    "income": income,
                    "expenses": expenses
                    }
            with open("transactions.json","w") as file:
                data = json.dump(data, file)
        # View All Transactions
        elif choice == 3:
            print("---Income Transactions---")
            for transaction in income:
                 print("Type: ",transaction['type'])
                 print("Amount: ",transaction['amount'])
                 print("Category: ",transaction['category'])
                 print("Description: ",transaction['description'])
            print("---Expense Transactions---")
            for transaction in expenses:
                print("Type: ",transaction['type'])
                print("Amount: ",transaction['amount'])
                print("Category: ",transaction['category'])
                print("Description: ",transaction['description'])
        # Search Transactions
        elif choice == 4:
            search = input("What do you want to search? ").lower()
            for transaction in income:
                if search == transaction['category'].lower():
                    print("Type: ",transaction['type'])
                    print("Amount: ",transaction['amount'])
                    print("Category: ",transaction['category'])
                    print("Description: ",transaction['description'])
            for transaction in expenses:
                if search == transaction['category'].lower():
                    print("Type: ",transaction['type'])
                    print("Amount: ",transaction['amount'])
                    print("Category: ",transaction['category'])
                    print("Description: ",transaction['description'])
        # Delete Transaction
        elif choice == 5:
            choice = int(input("""Enter Delete from:
                            1. Income or 2. Expense: """))
            if choice == 1:
                print("---Income Transactions---")
                for index,transaction in enumerate(income):
                    print(index +1,transaction['category'])
                del_income = int(input("Enter the no of Category you want to delete: "))
                income.pop(del_income - 1)
                data = {
                        "income": income,
                        "expenses": expenses
                    }
                with open("transactions.json","w") as file:
                    json.dump(data, file)
                print("Income transaction deleted successfully!")
            elif choice == 2:
                print("---Expense Transactions---")
                for index,transaction in enumerate(expenses):
                    print(index +1,transaction['category'])
                del_expenses = int(input("Enter the no of Category you want to delete: "))
                expenses.pop(del_expenses - 1) 
                data = {
                        "income": income,
                        "expenses": expenses
                    }
                with open("transactions.json","w") as file:
                    json.dump(data, file)
                print("Expense transaction deleted successfully!")
        # Financial Summary
        elif choice == 6:
            print("---FINANCIAL SUMMARY---")
            total_income = 0
            for add_income in income:
                 total_income += add_income['amount']
            print("Total Income: ",total_income)
            total_expense = 0
            for add_expense in expenses:
                    total_expense += add_expense['amount']
            print("Total Expense :",total_expense)
            print("Balance: ",total_income - total_expense)
        # Good bye
        elif choice == 7:
             print("Good bye!") 
             break  
        else:
            print("Invalid Choice")
            