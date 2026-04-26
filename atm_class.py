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
