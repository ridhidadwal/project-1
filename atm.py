from datetime import datetime

class ATM:
    """Simple ATM System with balance, withdrawal, deposit, and transaction history"""
    
    def __init__(self, initial_balance=0):
        """Initialize ATM with initial balance"""
        self.balance = initial_balance
        self.transactions = []
        
        if initial_balance > 0:
            self.transactions.append({
                'type': 'INITIAL',
                'amount': initial_balance,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'balance_after': self.balance
            })
    
    def display_balance(self):
        """Display current account balance"""
        print("\n" + "="*40)
        print("CURRENT BALANCE")
        print("="*40)
        print(f"Your current balance: ${self.balance:.2f}")
        print("="*40 + "\n")
    
    def withdraw(self, amount):
        """Withdraw money from account"""
        print("\n" + "="*40)
        print("WITHDRAWAL")
        print("="*40)
        
        if amount <= 0:
            print("❌ Error: Withdrawal amount must be positive!")
            print("="*40 + "\n")
            return False
        
        if amount > self.balance:
            print(f"❌ Error: Insufficient funds!")
            print(f"   Available balance: ${self.balance:.2f}")
            print(f"   Requested amount: ${amount:.2f}")
            print("="*40 + "\n")
            return False
        self.balance -= amount
        self.transactions.append({
            'type': 'WITHDRAWAL',
            'amount': amount,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'balance_after': self.balance
        })
        
        print(f"✓ Successfully withdrawn: ${amount:.2f}")
        print(f"  Remaining balance: ${self.balance:.2f}")
        print("="*40 + "\n")
        return True
    
    def deposit(self, amount):
        """Deposit money into account"""
        print("\n" + "="*40)
        print("DEPOSIT")
        print("="*40)

        if amount <= 0:
            print("❌ Error: Deposit amount must be positive!")
            print("="*40 + "\n")
            return False
        
        self.balance += amount
        self.transactions.append({
            'type': 'DEPOSIT',
            'amount': amount,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'balance_after': self.balance
        })
        
        print(f"✓ Successfully deposited: ${amount:.2f}")
        print(f"  New balance: ${self.balance:.2f}")
        print("="*40 + "\n")
        return True
    
    def print_statement(self):
        """Print transaction history/statement"""
        print("\n" + "="*70)
        print("ACCOUNT STATEMENT - TRANSACTION HISTORY")
        print("="*70)
        
        if not self.transactions:
            print("No transactions found.")
            print("="*70 + "\n")
            return
        
        print(f"{'Date & Time':<20} {'Type':<12} {'Amount':<12} {'Balance':<12}")
        print("-"*70)
        
        for transaction in self.transactions:
            timestamp = transaction['timestamp']
            trans_type = transaction['type']
            amount = transaction['amount']
            balance = transaction['balance_after']
            
            print(f"{timestamp:<20} {trans_type:<12} ${amount:>10.2f} ${balance:>10.2f}")
        
        print("="*70)
        print(f"Total Transactions: {len(self.transactions)}")
        print(f"Current Balance: ${self.balance:.2f}")
        print("="*70 + "\n")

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
    
    # Main menu loop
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
            atm.display_balance()
        
        elif choice == '2':
            try:
                amount = float(input("\nEnter withdrawal amount ($): $"))
                atm.withdraw(amount)
            except ValueError:
                print("\n❌ Invalid input! Please enter a valid amount.\n")
        
        elif choice == '3':
            try:
                amount = float(input("\nEnter deposit amount ($): $"))
                atm.deposit(amount)
            except ValueError:
                print("\n❌ Invalid input! Please enter a valid amount.\n")
        
        elif choice == '4':
            atm.print_statement()
        
        elif choice == '5':
            print("\n" + "="*40)
            print("Thank you for using ATM System!")
            print("="*40 + "\n")
            break
        
        else:
            print("\n❌ Invalid option! Please select 1-5.\n")

if __name__ == "__main__":
    main()
