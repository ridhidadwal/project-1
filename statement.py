def print_statement(atm):
    """Print transaction history/statement"""
    print("\n" + "="*70)
    print("ACCOUNT STATEMENT - TRANSACTION HISTORY")
    print("="*70)
    
    if not atm.transactions:
        print("No transactions found.")
        print("="*70 + "\n")
        return
    
    print(f"{'Date & Time':<20} {'Type':<12} {'Amount':<12} {'Balance':<12}")
    print("-"*70)
    
    for transaction in atm.transactions:
        timestamp = transaction['timestamp']
        trans_type = transaction['type']
        amount = transaction['amount']
        balance = transaction['balance_after']
        
        print(f"{timestamp:<20} {trans_type:<12} ${amount:>10.2f} ${balance:>10.2f}")
    
    print("="*70)
    print(f"Total Transactions: {len(atm.transactions)}")
    print(f"Current Balance: ${atm.balance:.2f}")
    print("="*70 + "\n")
