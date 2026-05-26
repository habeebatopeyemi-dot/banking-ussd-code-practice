balance = 15000
loan_balance = 35000
def validate_pin():
    pin = "1220" 
    user_pin = input("Enter your pin: ")
    if user_pin == pin:
        return True
    else:
        print("Incorrect pin")
        return False
    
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


if menu_option == "1":
    amount = int(input("enter amount: "))
    if amount <= balance:
        if validate_pin():
            balance = balance - amount
            print(f"Airtime purchase successful")
    else:
        print("Insufficient funds")
elif menu_option == "2":
    recipient_number = input("enter recipient mobile number: ")
    amount = int(input("enter amount: "))
    if amount <= balance:
        if validate_pin():
            balance = balance - amount
            print(f"Airtime sent to {recipient_number}. New balance: N{balance}")
    else:
        print("Insufficient funds")
elif menu_option == "3":
    print("""\nPurchase Data for:
    1. self
    2. 3rd Party""")
    receiver_option = input("Enter option (1 or 2): ")
    if receiver_option == "1":
        print("""\nPurchase Data for")
        1. Daily
        2. Weekly
        3. Monthly""")
        validity_period = input("Enter option (1, 2, 3): ")
        if validity_period == "1":
            print("""Select Bundle 
            1. 110MB 1 Day N100
            2. 230MB 1 Day N200
            3. 500MB 1 Day N350
            4. 1GB + 2mins 1 Day N500""")
            bundle_choice = input("Enter option (1-4): ")
            if bundle_choice in ["1", "2", "3", "4"]: 
                amounts = {"1": 100, "2": 200, "3": 350, "4": 500}
                charge_amount = amounts[bundle_choice]
                print(f"You will be charged N{"charge_amount"} for the purchase.")
                input("press enter to continue... ")
                if charge_amount <= balance:
                    if validate_pin():
                        balance = balance - charge_amount
                        print(f"Data purchase successful. Balance: N{balance}")
                else:
                    print("Insufficient funds")
            else: 
                print("Invalid selection")
elif menu_option == "4":
    recipient_account = input("Enter recipient account number: ")
    amount = int(input("Enter amount: "))
    if amount <= balance:
        if validate_pin():
            balance = balance - amount
            print(f"Transfer successful. Balance: N{balance}")
    else:
        print("Insufficient funds")
elif menu_option == "5":
    recipient_account = input("Enter recipient account number: ")
    recipient_bank = input("Enter recipient bank: ")
    amount = int(input("Enter amount: "))
    if amount <= balance:
        if validate_pin():
            balance = balance - amount
            print(f"Transfer of N{amount} to {recipient_account} successful.")
    else:
        print("Insufficient funds")
elif menu_option == "6":
    print("""1. Quick Credit
    2. Salary Advance
    3. NYSC Advance
    4. Airtime Loan
    5. Loan Balance""")
    loan_option = input("Enter option (1-5): ")
    if loan_option in ["1", "2", "3", "4"]:
        print("Your credit_limit is: 55000 at 1% daily interest")
        loan_amount = int(input("Enter loan amount: "))
        if loan_amount <= 55000:
            if validate_pin():
                loan_balance = loan_balance + loan_amount
                print(f"Loan of N{loan_amount} approved successfully.") 
        else:
            print("Amount exceeds your maximum credit limit")
    elif loan_option == "5":
        print(f"Your outstanding loan balance is N{loan_balance}")
elif menu_option == "7":
    print("""1. Electricity Prepaid/Postpaid
    2. Cable TV (DSTV/GOTV/StarTimes)
    3. Internet Services""")
    bill_choice = input("Enter option (1-3): ")
    if bill_choice in ["1", "2", "3"]:
        number = input("Enter Customer/Smartcard Number: ")
        bill_amount = int(input("Enter amount to pay: "))
        if bill_amount <= balance:
            if validate_pin():
                balance = balance - bill_amount
                print(f"Payment successful")
        else:
            print("Insufficient funds")
    else:
        print("Invalid selection")
elif menu_option == "8":
    print(f"Your account balance is N{balance}")
elif menu_option == "9":
    print("\nThank you for using our ussd service.")
    exit()