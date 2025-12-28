
# Expense Tracker Project 

expensesList = [] #list of expenses in form of dictionary 
print(" Welcome to Your Pocket: Expense Tracker :) ")

while True:
    print("(:MENU:)")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expense")
    print("4. Exit")

    choice= int(input("Please Enter Your Choice :) "))

# 1.ADD Expense
    if(choice == 1):
        date= input("Enter the date of Expense: ")
        category= input("Enter Category of Expense(Food, Travel, dress): ")
        description= input("Add Description: ")
        amount= float(input("Enter the amount: "))

        expense= {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)
        print(" \n HOO GAYA!!!!!. Expense is added succesfully")

#2. VIEW ALL EXPENSES 
    elif(choice == 2):
        if( len(expensesList)==0 ):
            print("No Expenses Added,go and add it first. ")
        else:
           print("Here's Your all Expenses")
           count= 1
           for eachexpense in expensesList:
                print(f"Expense Number {count} -> {eachexpense["date"]}, {eachexpense["category"]}, {eachexpense["description"]}, {eachexpense["amount"]} ")
                count= count+1

#3. View TOtal Spending 
    elif(choice == 3):
        total= 0
        for eachexpense in expensesList:
            total = total + eachexpense["amount"]

        print("\n Total Expense = ", total)

#4. EXIT 
    elif(choice == 4):
        print("THANKYOU :) for using our Expense Tracker")
        break

    else:
        print(" INVALID COICE :( !! Please enter (1,2,3,4)")