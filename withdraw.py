from datetime import datetime

def withdraw(atm, amount):
    """Withdraw money from account"""
    print("\n" + "="*40)
    print("WITHDRAWAL")
    print("="*40)
    
   
    if amount <= 0:
        print("❌ Error: Withdrawal amount must be positive!")
        print("="*40 + "\n")
        return False
    
    if amount > atm.balance:
        print(f"❌ Error: Insufficient funds!")
        print(f"   Available balance: ${atm.balance:.2f}")
        print(f"   Requested amount: ${amount:.2f}")
        print("="*40 + "\n")
        return False
    
  
    atm.balance -= amount
    atm.transactions.append({
        'type': 'WITHDRAWAL',
        'amount': amount,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'balance_after': atm.balance
    })
    
    print(f"✓ Successfully withdrawn: ${amount:.2f}")
    print(f"  Remaining balance: ${atm.balance:.2f}")
    print("="*40 + "\n")
    return True
