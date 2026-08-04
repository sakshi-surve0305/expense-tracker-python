# EXPENSE TRACKER
expenses=[] #Add the expense in list format
print("**Welcome To Expense Tracker**")

while True:
    print("=*=*MENU*=*=")
    print("1.Add Expense")
    print("2.View All Expense")
    print("3.View Total Amount")
    print("4.Exit")
    
    choice=int(input("Enter Your Choice:"))
    
    # 1.Add Expense
    if(choice==1):
        date=input("Which Date You Spent money?:")
        category=input("Enter Your Category To Spent Money:(Food,Cloth,Stationary,Home")
        description=input("Enter Your Description For Your Category:")
        amount=float(input("Enter the total Amount:"))
        
        expense= {
            "date":date,
            "category":category,
            "description":description,
            "amount":amount,
        }
        
        expenses.append(expense)
        print(" \n Done! Your Expenses Added Successfully")
        
    #2.View All Expense
    elif(choice==2):
        if(len(expenses)==0):
            print("Please First Add Your Spend Money")
        else:
            print("==== See Your All Expense ====")
            count=1
            for i in expenses:
                print(f"Expense No{count} -> {i["date"]},{i["category"]},{i["description"]},{i["amount"]}")
                count +=1
                
    #3.Total Expenses
    elif(choice==3):
        total=0
        for i in expenses:
            total=total+i["amount"]
            
        print("\n Total Expenses",total)
    
    #4.Exit
    elif(choice==4):
        print("Thank You For Visit Expense Tracker\n")
        print("Save Money..For Nedded Time")
        break
    else:
        print("Invalid Choice..Try Again Please")
    
            
    