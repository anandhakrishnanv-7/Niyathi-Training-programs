pin = "1234"
balance = 5000
pin_user = input("Enter the pin: ")
if pin == pin_user:
    print("Correct pin, what do you wish to do?")
    print("Withdraw -> 1")
    print("Deposit -> 2")
    action = input("")
    if action == '1':
        amount = int(input("Enter the amount to withdraw: "))
        if amount > balance:
            print("Insufficient Balance")
        else:
            print(f"{amount}Rs withdrawn")
            balance = balance - amount
    elif action == '2':
        amount_save = int(input("Enter the amount you want to deposit: "))
        balance = balance + amount_save
    else:
        print("Invalid action")
else:
    print("Incorrect pin")