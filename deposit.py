from datetime import datetime

def deposit(atm, amount):
    """Deposit money into account"""
    print("\n" + "="*40)
    print("DEPOSIT")
    print("="*40)
    
    
    if amount <= 0:
        print("❌ Error: Deposit amount must be positive!")
        print("="*40 + "\n")
        return False
    
  
    atm.balance += amount
    atm.transactions.append({
        'type': 'DEPOSIT',
        'amount': amount,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'balance_after': atm.balance
    })
    
    print(f"✓ Successfully deposited: ${amount:.2f}")
    print(f"  New balance: ${atm.balance:.2f}")
    print("="*40 + "\n")
    return True
