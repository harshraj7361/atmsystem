# MINI ATM SYSTEM
account = {
    "Name":"person",
    "Balance":10000,
    "pin":"1234",
    "type":"saving account"
}
print("===MINI ATM===")

pin =input("Enter your pin:")

if pin == account["pin"]:
    while True:
        print("**ATM MENU**")
        print("1.check balance")
        print("2.Deposit money")
        print("3.Withdraw money")
        print("4.Account details ")
        print("5.EXIT")

        choice=input("Enter your choice:")
        if choice=="1":
            print("YOUR BALANCE IS ", account ["Balance"])

        elif choice=="2":
            amount=int(input("Enter your amount:"))

            if amount>0:
                account["Balance"]=account["Balance"] + amount
                print("Money deposited succesfully")
                print("NEW BALANCE IS ",account ["Balance"])
            else:
                print("Invalid amount")

        elif choice=="3":
            amount=int(input("Enter your amount:"))
            if amount<=0:
                print("Invalid amount")
            elif amount>account["Balance"]:
                print("Insufficient balance")
            else:
                account["Balance"]=account["Balance"]-amount
                print("COLLECT YOUR CASH:")
                print("NEW BALANCE IS ",account ["Balance"]) 

        elif choice=="4":
            print("\nACCOUNT NAME:",account["Name"]) 
            print("\nACCOUNT BALANCE:",account ["Balance"])
            print("\nACCOUNT TYPE:",account["type"])

        elif choice=="5":
            print("THANK YOU")
            break
        else:
             print("Invalid choice")

else:
    print("Invalid pin")
    print("Access denied")    


