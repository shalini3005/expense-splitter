class ExpenseSplitter:

    def __init__(self):
        self.users = {}
        self.total = 0
        self.num_people = 0
        self.balances = {}

    def addPeople(self):
        self.users.clear()
        self.num_people = int(input("Enter the number of people: "))
        print("Enter names:")
        for i in range(self.num_people):
            name_people = input(f"Person {i + 1}: ")
            self.users[name_people] = 0


    def expenses(self,i):
        print(f"Expense {i + 1}:")
        amount = float(input("Enter the amount: "))
        paid_by = input("Paid by: ")
        if amount <= 0:
            print("Amount must be greater than 0")
            return 0

        if paid_by not in self.users:
            print("Person not found")
            return 0

        self.users[paid_by] += amount
        self.total += amount
        return amount

    def summary(self):
        if self.num_people == 0:
            print("Add people and expenses first!")
            return
        print("\n---Summary---")
        print(f"Total expense: Rs.{self.total:.2f}")
        split = self.total / self.num_people
        print(f"Each person should pay: Rs. {split:.2f}")

        print("\n---Balance Splitter---")

        self.balances = {}
        for person, paid in self.users.items():
            balance = paid - split
            self.balances[person] = balance

            if balance > 0:
                print(f"{person} should receive Rs. {balance:.2f}")
            elif balance < 0:
                print(f"{person} owes Rs. {-balance:.2f}")
            else:
                print(f"{person} is settled up")

        return self.balances

    def settlements(self):
        if not self.balances:
            print("Please calculate summary first!")
            return

        print("---Settlements---")

        debt = {}
        cre = {}

        for person, balance in self.balances.items():
            if balance > 0:
                cre[person] = balance
            elif balance < 0:
                debt[person] = -balance

        while debt and cre:
            debtor = list(debt.keys())[0]
            creditor = list(cre.keys())[0]

            pay_amount = min(debt[debtor], cre[creditor])

            print(f"{debtor} pays {creditor}: Rs. {pay_amount:.2f}")

            debt[debtor] -= pay_amount
            cre[creditor] -= pay_amount

            if debt[debtor] == 0:
                del debt[debtor]

            if cre[creditor] == 0:
                del cre[creditor]

        if not debt and not cre:
            print("All expenses are settled.")

    def view_balance(self):
        if not self.users:
            print("Please add people first!")
        else:
            for people,amt in self.users.items():
                print(f"{people} : {amt:.2f}")

    def run(self):
        print("""
        --- Expense Splitter ---
        
        1. Add People
        2. Add Expense
        3. View Balances
        4. View Summary
        5. Settle Balances
        6. Exit""")
        while True:
            choice = int(input("\nEnter your choice: "))
            if choice == 1:
                self.addPeople()

            elif choice == 2:
                if not self.users:
                    print("please add people first!")
                    continue
                exp = int(input("Enter the number of expenses: "))
                for i in range(exp):
                    self.expenses(i)

            elif choice == 3:
                self.view_balance()

            elif choice == 4:
                self.summary()

            elif choice == 5:
                self.settlements()

            elif choice == 6:
                print("Thank you for your time!")
                break

            else:
                print("Invalid choice. Try again.")


app = ExpenseSplitter()
app.run()