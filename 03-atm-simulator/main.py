balance = 1000000

def check_balance(current_balance):
    print("Your balance is:", current_balance)

def withdraw(current_balance):
    amount = int(input("Enter amount to withdraw: "))
    if 0 < amount <= current_balance:
        new_balance = current_balance - amount
        print("Withdrawal successful")
        print("New balance:", new_balance)
        return new_balance
    else:
        print("Insufficient balance or invalid amount")
        return current_balance

def deposit(current_balance):
    amount = int(input("Enter amount to deposit: "))
    if amount > 0:
        new_balance = current_balance + amount
        print("Deposit successful")
        print("New balance:", new_balance)
        return new_balance
    else:
        print("Invalid amount")
        return current_balance

def main():
    global balance 
    
    while True:
        print("\n----- ATM Menu -----")
        print("1. Check Balance")
        print("2. Withdraw")
        print("3. Deposit")
        print("4. Exit")

        try:
            choice = int(input("Select option: "))

            if choice == 1:
                check_balance(balance)

            elif choice == 2:
                balance = withdraw(balance)

            elif choice == 3:
                balance = deposit(balance)

            elif choice == 4:
                print("Goodbye!")
                break

            else:
                print("Invalid selection")
        except ValueError:
            print("Error: Please enter a valid number.")

if __name__ == "__main__":
    main()
