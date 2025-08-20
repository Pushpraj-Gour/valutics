import os


class Transaction:
    def __init__(self, trans_type, amount, category, note=""):
        self.trans_type = trans_type    
        self.amount = amount     
        self.category = category  
        self.note = note

    def __str__(self):
        return f"{self.trans_type} | {self.amount} | {self.category} | {self.note}"

    def to_file_line(self):
        return f"{self.trans_type}|{self.amount}|{self.category}|{self.note}\n"

    @staticmethod
    def from_text(line):
        parts = line.strip().split("|")
        if len(parts) != 4:
            return None
        trans_type, amount, category, note = parts
        try:
            amount = float(amount)
        except ValueError:
            return None
        return Transaction(trans_type, amount, category, note)


class BudgetTracker:
    def __init__(self):
        self.transactions = []
        self.load_transactions()

    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        print("Transaction added\n")

    def list_transactions(self):
        if not self.transactions:
            print("No transactions yet.\n")
            return
        for idx, trans in enumerate(self.transactions):
            print(f"{idx+1}. {trans}")
        print()

    def filter_transactions(self, trans_type=None, category=None):
        results = self.transactions
        if trans_type:
            results = [t for t in results if t.trans_type == trans_type]
        if category:
            results = [t for t in results if t.category == category]

        if not results:
            print("No transactions found.\n")
            return

        for idx, trans in enumerate(results):
            print(f"{idx+1}. {trans}")
        print()

    def summary(self):
        income = sum(t.amount for t in self.transactions if t.trans_type == "income")
        expense = sum(t.amount for t in self.transactions if t.trans_type == "expense")
        balance = income - expense
        print("==== Summary ====")
        print(f"Total Income : {income}")
        print(f"Total Expense: {expense}")
        print(f"Balance      : {balance}\n")

    def save_transactions(self):
        with open("transaction.txt", "w") as f:
            for trans in self.transactions:
                f.write(trans.to_file_line())

    def load_transactions(self):
        if os.path.exists("transaction.txt"):
            with open("transaction.txt", "r") as f:
                for line in f:
                    trans = Transaction.from_text(line)
                    if trans:
                        self.transactions.append(trans)

def main():
    tracker = BudgetTracker()

    while True:
        print("---------------- Budget Tracker ----------------")
        print("1. Add Transaction")
        print("2. List All Transactions")
        print("3. Filter Transactions")
        print("4. View Summary")
        print("5. Save and Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            trans_type = input("Type (income/expense): ").strip().lower()
            if trans_type not in ["income", "expense"]:
                print("Invalid entry try again.\n")
                continue
            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("Amount must be a number.\n")
                continue
            except Exception as e:
                print(f"Invalid entry: {e}")
                continue
            category = input("Category: ")
            note = input("Note (optional): ")
            trans_detail_str = Transaction(trans_type, amount, category, note)
            tracker.add_transaction(trans_detail_str)

        elif choice == "2":
            tracker.list_transactions()

        elif choice == "3":
            filter_choice = input("Filter by 'type' or 'category': ").strip().lower()

            if filter_choice == "type":
                t_type = input("Enter type (income/expense): ").strip().lower()
                if t_type not in ["income", "expense"]:
                    print("Invalid type.\n")
                    continue
                tracker.filter_transactions(trans_type=t_type)

            elif filter_choice == "category":
                cat = input("Enter category: ").strip()
                tracker.filter_transactions(category=cat)

            else:
                print("Invalid input.\n")

        elif choice == "4":
            tracker.summary()

        elif choice == "5":
            tracker.save_transactions()
            print("Data saved.")
            break
        else:
            print("Invalid choice. Try again.")
            print()

if __name__ == "__main__":
    main()