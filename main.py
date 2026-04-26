from atm_class import ATM
from balance import display_balance
from withdraw import withdraw
from deposit import deposit
from statement import print_statement


def main():
    """Main ATM interface"""
    print("\n" + "="*40)
    print("WELCOME TO ATM SYSTEM")
    print("="*40 + "\n")
    
   
    try:
        initial_balance = float(input("Enter initial balance ($): $"))
        if initial_balance < 0:
            print("❌ Initial balance cannot be negative!")
            return
        atm = ATM(initial_balance)
    except ValueError:
        print("❌ Invalid input! Please enter a valid amount.")
        return
    
   
    while True:
        print("\n" + "="*40)
        print("MAIN MENU")
        print("="*40)
        print("1. Display Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Print Statement")
        print("5. Exit")
        print("="*40)
        
        choice = input("\nSelect an option (1-5): ").strip()
        
        if choice == '1':
            display_balance(atm)
        
        elif choice == '2':
            try:
                amount = float(input("\nEnter withdrawal amount ($): $"))
                withdraw(atm, amount)
            except ValueError:
                print("\n❌ Invalid input! Please enter a valid amount.\n")
        
        elif choice == '3':
            try:
                amount = float(input("\nEnter deposit amount ($): $"))
                deposit(atm, amount)
            except ValueError:
                print("\n❌ Invalid input! Please enter a valid amount.\n")
        
        elif choice == '4':
            print_statement(atm)
        
        elif choice == '5':
            print("\n" + "="*40)
            print("Thank you for using ATM System!")
            print("="*40 + "\n")
            break
        
        else:
            print("\n❌ Invalid option! Please select 1-5.\n")


if __name__ == "__main__":
    main()
