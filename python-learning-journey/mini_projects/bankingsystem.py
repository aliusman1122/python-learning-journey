def show_balance(balance):
    print(f"your balance is ${balance:.2f}")
def deposit():
    print("*********************")
    amount=float(input("Enter the amount to be deposited: $"))
    print("*********************")
    if amount<0:
        print("*********************")
        print("That was not a valid amount")
        print("*********************")
        return 0
    else:
        return amount
def withdraw(balance):
    print("*********************")
    amount=float(input("Enter the amount to be withdraw: $"))
    print("*********************")
    if amount<0:
        print("*********************")
        print("amount must be greater than 0")
        print("*********************")
        return 0
    elif amount>balance:
        print("*********************")
        print("insufficient balance")
        print("*********************")
        return 0
    else:
        return amount
def main():
    balance = 0
    is_running=True
    while is_running:
        print("*********************")
        print("   Banking System    ")
        print("*********************")
        print("1.Show Balance")
        print("2.Deposit amount")
        print("3.Withdraw amount")
        print("4.Exit")
        print("*********************")
        choice =int(input("Enter the choice (1-4): "))
        if choice==1:
            show_balance(balance)
        elif choice==2:
            balance+=deposit()
        elif choice==3:
            balance-=withdraw(balance)
        elif choice==4:
            is_running=False
        else:
            print("*********************")
            print("Invalid choice.")
            print("*********************")
    print("*********************")
    print("Thank you! have a nice day")
    print("*********************")
if __name__=="__main__":
    main()