def display_balance(atm):
    """Display current account balance"""
    print("\n" + "="*40)
    print("CURRENT BALANCE")
    print("="*40)
    print(f"Your current balance: ${atm.balance:.2f}")
    print("="*40 + "\n")
