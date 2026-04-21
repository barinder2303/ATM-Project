from atm import *

print("START")

# Login first
if not login():
    exit()

# Menu loop
while True:
    print("\n======= 🏧 ATM MENU =======")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Mini Statement")
    print("5. Account Summary")
    print("6. Transfer Money")
    print("7. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except:
        print("❌ Please enter a number")
        continue

    if choice == 1:
        check_balance()

    elif choice == 2:
        deposit()

    elif choice == 3:
        withdraw()

    elif choice == 4:
        show_transactions()

    elif choice == 5:
        account_summary()

    elif choice == 6:
        transfer()

    elif choice == 7:
        print("🙏 Thank you for using ATM")
        break

    else:
        print("⚠️ Invalid choice")