from database import balance, pin, transactions, daily_limit, withdrawn_today
import datetime

# Login system
def login():
    attempts = 3
    while attempts > 0:
        try:
            user_pin = int(input("Enter your PIN: "))
        except:
            print("❌ Enter numbers only")
            continue

        if user_pin == pin:
            print("Login Successful ✅")
            return True
        else:
            attempts -= 1
            print(f"Wrong PIN ❌ Attempts left: {attempts}")

    print("🚫 Card Blocked!")
    return False


# Check balance
def check_balance():
    print(f"💰 Current Balance: ₹{balance}")


# Deposit
def deposit():
    global balance
    amount = int(input("Enter amount: "))
    balance += amount
    transactions.append(f"Deposited ₹{amount} on {datetime.datetime.now()}")
    print("✅ Deposited")


# Withdraw
def withdraw():
    global balance
    amount = int(input("Enter amount: "))

    if amount <= balance:
        balance -= amount
        transactions.append(f"Withdrawn ₹{amount} on {datetime.datetime.now()}")
        print("💵 Take cash")
    else:
        print("❌ Insufficient balance")


# Transactions
def show_transactions():
    print("\n📄 Transactions:")
    for t in transactions:
        print(t)


# Summary
def account_summary():
    print("\n📊 Summary")
    print("Total transactions:", len(transactions))


# Transfer
def transfer():
    global balance
    acc = input("Enter account: ")
    amount = int(input("Enter amount: "))

    if amount <= balance:
        balance -= amount
        transactions.append(f"Transferred ₹{amount} to {acc}")
        print("✅ Transfer done")
    else:
        print("❌ Insufficient balance")