class ATM:
    def __init__(self, balance=0):
        self.balance = balance

    def check_balance(self):
        print(f"Your current balance is: Rs. {self.balance}")

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        print(f"Rs. {amount} deposited successfully.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"Rs. {amount} withdrawn successfully.")


class ATMController:
    def __init__(self):
        self.atm = ATM(balance=5000)  # starting balance

    def run(self):
        while True:
            print("\n=== ATM Simulation ===")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")
            choice = input("Enter your choice (1-4): ").strip()

            if choice == "1":
                self.atm.check_balance()
            elif choice == "2":
                try:
                    amount = float(input("Enter amount to deposit: "))
                    self.atm.deposit(amount)
                except ValueError:
                    print("Please enter a valid amount.")
            elif choice == "3":
                try:
                    amount = float(input("Enter amount to withdraw: "))
                    self.atm.withdraw(amount)
                except ValueError:
                    print("Please enter a valid amount.")
            elif choice == "4":
                print("Thank you for using the ATM. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    controller = ATMController()
    controller.run()
