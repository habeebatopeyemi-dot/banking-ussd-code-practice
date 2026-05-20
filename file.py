menu_option =input("""1. Airtime-Self
2. Airtime-Others
3. Data
4. Transfer-GTB
5. Transfer-Others
6. Loans
7. Pay Bills
8. A/C Balance
9. Exit
Select an option: """)
balance = 15000
correct_pin = 1220
loan_balance = 35000
if menu_option == "1":
    amount = int(input("enter amount: "))
    if amount <= balance:
        pin = int(input("Enter your pin: "))
        if pin == correct_pin:
            print("Airtime recharge successful")
        else:
            print("Incorrect pin")
    else:
        print("Insufficient funds")
elif menu_option == "2":
    recipient_number = input("enter recipient mobile number: ")
    amount = int(input("enter amount: "))
    if amount <= balance:
        pin = int(input("Enter your pin: "))
        if pin == correct_pin:
            print(f"Airtime recharge to {recipient_number} successful")
        else:
            print("Incorrect pin")
    else:
        print("Insufficient funds")
elif menu_option == "3":
    print("\nPurchase Data for:")
    print("1. self")
    print("2. 3rd Party")
    receiver_option = input("Enter option (1 or 2): ")
    if receiver_option == "1":
        print("\nPurchase Data for")
        print("1. Daily")
        print("2. Weekly")
        print("3. Monthly")
        time = input("Enter option (1, 2, 3): ")
        if time == "1":
            print("Select Bundle") 
            print("1. 110MB 1 Day N100")
            print("2. 230MB 1 Day N200")
            print("3. 500MB 1 Day N350")
            print("4. 1GB + 1.5mins 1 Day N500")
            print("5. Next")
            bundle_choice = input("Enter option(1-5): ")
            if bundle_choice == "1": 
                amount = 100
                print("You will be charged N100 for the purchase of 100MB 1 Day plan.")
                input("press ok to continue... ")
            elif bundle_choice == "2":
                amount = 200
                print("You will be charged N200 for the purchase of 230MB 1 Day plan.")
                input("press ok to continue... ")
            elif bundle_choice == "3":
                amount = 350
                print("You will be charged N350 for the purchase of 500MB 1 Day plan.")
                input("press ok to continue..." )
            elif bundle_choice == "4":
                amount = 500
                print("You will be charged N500 for the purchase of 1GB + 1.5mins 1 Day plan.")
                input("press ok to continue... ")
            if amount <= balance:
                 pin = int(input("Enter your pin: "))
                 if pin == correct_pin:
                    print("Data Purchase successful")
                 else:
                    print("Incorrect pin")
            else:
                print("Insufficient balance")
        elif time in ["2", "3"]:
            print("\n[Feature Coming Soon] Weekly and Monthly bundles are not configured yet.")
        else: 
            print("Invalid selection")
    elif receiver_option== "2":
        recipient_number = input("Enter recipient_number: ")
        print("\nPurchase Data for")
        print("1. Daily")
        print("2. Weekly")
        print("3. Monthly")
        time = input("Enter option (1, 2, 3): ")
        if time == "1":
            print("Select Bundle") 
            print("1. 110MB 1 Day N100")
            print("2. 230MB 1 Day N200")
            print("3. 500MB 1 Day N350")
            print("4. 1GB + 1.5mins 1 Day N500")
            print("5. Next")
            bundle_choice = input("Enter option(1-5): ")
            if bundle_choice == "1":
                amount = 100
                print("You will be charged N100 for the purchase of 100MB 1 Day plan.")
                input("press ok to continue... ")
            elif bundle_choice == "2":
                amount = 200
                print("You will be charged N200 for the purchase of 230MB 1 Day plan.")
                input("press ok to continue... ")
            elif bundle_choice == "3":
                amount = 350
                print("You will be charged N350 for the purchase of 500MB 1 Day plan.")
                input("press ok to continue... ")
            elif bundle_choice == "4":
                amount = 500
                print("You will be charged N500 for the purchase of 1GB + 1.5mins 1 Day plan.")
                input("press ok to continue... ")
            if amount <= balance:
                pin = int(input("Enter your pin: "))
                if pin == correct_pin:
                    print(f"Data Purchase to {recipient_number} successful")
                else:
                    print("Incorrect pin")
            else:
                print("Insufficient balance")
        elif time in ["2", "3"]:
            print("\n[Feature Coming Soon] Weekly and Monthly bundles are not configured yet.")
    else:
        print("Invalid selection")
elif menu_option == "4":
    recipient_account = input("Enter recipient account number: ")
    amount = int(input("Enter amount: "))
    if amount <= balance:
        pin = int(input("Enter your pin: "))
        if pin == correct_pin:
            print(f"Transfer of {amount} to {recipient_account} successful")
        else:
            print("Incorrect pin")
    else:
        print("Insufficient funds")
elif menu_option == "5":
    recipient_account = input("Enter recipient account number: ")
    recipient_bank = input("Enter recipient bank: ")
    amount = int(input("Enter amount: "))
    if amount <= balance:
        pin = int(input("Enter your pin: "))
        if pin == correct_pin:
            print(f"Transfer of {amount} to {recipient_account} successful")
        else:
            print("Incorrect pin")
    else:
        print("Insufficient funds")
elif menu_option == "6":
    print("1. Quick Credit")
    print("2. Salary Advance")
    print("3. NYSC Advance")
    print("4. Airtime Loan")
    print("5. Loan Balance")
    loan_option = input("Enter option (1-5): ")
    if loan_option == "1":
        print("Your quick credit_limit is: 10000 at 1% daily interest")
        loan_amount = int(input("Enter loan amount: "))
        if loan_amount <= 10000:
            pin = int(input("Enter your pin: "))
            if pin == correct_pin:
                print(f"Quick Credit of N{loan_amount} successful")
            else:
                print("Incorrect pin")
        else:
            print("Amount exceeds your maximum quick credit limit")
    elif loan_option == "2":
        print("Your salary advance limit is: 50000 at 5% monthly interest")
        loan_amount = int(input("Enter loan amount: "))
        if loan_amount <= 50000:
            pin = int(input("Enter your pin: "))
            if pin == correct_pin:
                print(f"Salary advance of N{loan_amount} approved")
            else:
                print("Incorrect pin")
        else:
            print("Amount exceeds your maximum salary advance limit")
    elif loan_option in ["3", "4"]:
        print(("\nFeature Coming Soon."))
    elif loan_option == "5":
        print(f"Your outstanding loan balance is N{loan_balance}")
elif menu_option == "7":
    print("1. Electricity Prepaid/Postpaid")
    print("2. Cable TV (DSTV/GOTV/StarTimes)")
    print("3. Internet Services")
    bill_choice = input("Enter option (1-3): ")
    if bill_choice in ["1", "2", "3"]:
        number = input("Enter Customer/Smartcard Number: ")
        bill_amount = int(input("Enter amount to pay: "))
        if bill_amount <= balance:
            pin = int(input("Enter your pin: "))
            if pin == correct_pin:
                print("\n  Payment Successful")
                print(f"Paid N{bill_amount} to account {number} successfully")
            else:
                print("Incorrect pin")
        else:
            print("Insufficient funds")
    else:
        print("Invalid selection")
elif menu_option == "8":
    print(f"Your account balance is N{balance}")
elif menu_option == "9":
    print("\nThank you for using our ussd service.")
    exit()