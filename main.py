import time
import os
import numpy as np
class ExpenseTracker:
    def __init__(self):
        self.name=""
        self.expenses= {
            "food":0,
            "transportation":0,
            "mobile bill":0,
            "rent": 0,
            "utilities":0,
            "groceries":0,
            "entertainment":0,
            "health":0,
            "others":0,
        }
        self.expenseCategory = {  
            1:"food",
            2:"transportation",
            3:"mobile bill",
            4: "rent",
            5: "utilities",
            6: "groceries",
            7: "entertainment",
            8: "health",
            9: "others",
        }
        self.dataFile=os.path.join("data", "expenses.txt")
        self.idFile = os.path.join("data","last_id.txt")
        self.currentFile =os.path.join("data","current.txt")
        os.makedirs("data",exist_ok=True)
        self.loadCurrentExpenses() 
    def loadCurrentExpenses(self):
        if not os.path.exists(self.currentFile):
            return
        try:
            with open(self.currentFile,"r",encoding="utf-8")as f:
                for line in f:
                    line=line.strip()
                    if":" not in line:
                        continue
                    key, _, value= line.partition(":")
                    key = key.strip()
                    if key in self.expenses:
                        try:
                            self.expenses[key]=float(value.strip())
                        except ValueError:
                            pass
        except PermissionError:
            print("Could not load previous data: file is open in another program.")
    def saveCurrentExpenses(self):
        try:
            with open(self.currentFile,"w",encoding="utf-8")as f:
                for key, value in self.expenses.items():
                    f.write(f"{key}:{value}\n")
        except PermissionError:
            print("Could not auto-save: file is open in another program.")
    def getNextId(self):
        if not os.path.exists(self.idFile):
            return 1
        try:
            with open(self.idFile,"r",encoding="utf-8")as f:
                return int(f.read().strip())+1
        except (ValueError, PermissionError):
            return 1
    def saveNextId(self,recordId):
        try:
            with open(self.idFile,"w",encoding="utf-8")as f:
                f.write(str(recordId))
        except PermissionError: 
            print("Could not update ID counter: file is open in another program.")

    def showMenu(self):
        print("Choose your category by entering the number:")
        print("1  -> Food")
        print("2  -> Transportation Cost")
        print("3  -> Mobile Bill")
        print("4  -> Rent")
        print("5  -> Utilities")
        print("6  -> Groceries")
        print("7  -> Entertainment")
        print("8  -> Health")
        print("9  -> Others")
        print("0  -> Exit")
    def addExpense(self):
        while True:
            categoryInput=input("\nChoose your category: ").strip() 
            try:
                category =int(categoryInput)
            except ValueError:
                print("Category must be a whole number. Please enter 0-9.")  
                continue
            if category==0:
                print("-"* 10+ "Exiting menu"+"-" * 10)
                break
            if category<1 or category >9:
                print("Invalid choice! Please enter a number between 1 and 9.")
                continue
            amountInput =input("Enter the amount: ").strip()
            try:
                amount=float(amountInput) 
            except ValueError:
                print("Amount must be a number. Please try again.") 
                continue
            if amount==0:
                print("Amount cannot be 0. Please enter a value greater than 0.")
                continue
            if amount<0:
                print("Invalid amount! Please enter a numerical value > 0.")
                continue
            if amount>10000000:
                print("Amount too large! Please enter a value under 10,000,000.")  
                continue
            key =self.expenseCategory[category]
            self.expenses[key]+=amount
            self.saveCurrentExpenses() 
            print(f"Added \u09f3 {amount:,.2f} successfully!")
        print("-" * 50)
        print("You have successfully added all your expenses.")
        print("Do you need any changes in your expense list?")
        print("If yes press/type: 1")
        print("If no  press/type: 0")
        while True:
            choiceInput = input("Enter your wish: ").strip().lower()  
            if choiceInput in("1","y","yes"):
                self.updateExpense()
                continue
            elif choiceInput in ("0","n","no"):
                print("Exiting...")
                print("Let's see total invoice of your list.")
                self.expenseDetails()
                self.saveExpenseData()
                break
            else:
                print("Enter/press 0 or 1. Nothing else.")
    def updateExpense(self):
        print("\nYou can now update anything in your tracker list.")
        self.showMenu()
        while True:
            categoryInput=input("\nChoose your category: ").strip()
            try:
                category=int(categoryInput)
            except ValueError:
                print("Category must be a whole number. Please enter 0-9.")
                continue
            if category==0:
                print("-"*10+"Quitting update menu" + "-"*10)
                break
            if category<1 or category>9:
                print("Invalid choice! Please enter a number between 1 and 9.")
                continue
            key=self.expenseCategory[category]
            print(f"Current {key}: \u09f3 {self.expenses[key]:,.2f}") 
            action = input("Type 'add' to add more, 'replace' to overwrite, or 'delete' to clear it: ").strip().lower()
            if action in ("delete","d"): 
                oldValue = self.expenses[key]
                self.expenses[key]=0
                self.saveCurrentExpenses()
                print(f"Cleared {key}: \u09f3 {oldValue:,.2f} -> \u09f3 0.00")
                continue
            amountInput= input("Enter the amount: ").strip()
            try:
                amount=float(amountInput)
            except ValueError:
                print("Amount must be a number. Please try again.")
                continue
            if amount==0:
                print("Amount cannot be 0.") 
                continue
            if amount<0:
                print("Invalid amount! Please enter a numerical value > 0.")
                continue
            oldValue=self.expenses[key]
            if action in ("add","a"):
                self.expenses[key]+=amount
            else:
                self.expenses[key]=amount  
            self.saveCurrentExpenses()  
            print(f"Updated {key}: \u09f3 {oldValue:,.2f} -> \u09f3 {self.expenses[key]:,.2f}") 

    def expenseDetails(self):  
        width=50
        print("\n"+"-" *width)
        print(f"| {'Expense Summary':^{width - 4}} |")
        print("-"*width)
        print(f"| {'1. Food':<25} : \u09f3 {self.expenses['food']:<16,.2f} |")
        print(f"| {'2. Transportation':<25} : \u09f3 {self.expenses['transportation']:<16,.2f} |")
        print(f"| {'3. Mobile Bill':<25} : \u09f3 {self.expenses['mobile bill']:<16,.2f} |")
        print(f"| {'4. Rent':<25} : \u09f3 {self.expenses['rent']:<16,.2f} |")
        print(f"| {'5. Utilities':<25} : \u09f3 {self.expenses['utilities']:<16,.2f} |")
        print(f"| {'6. Groceries':<25} : \u09f3 {self.expenses['groceries']:<16,.2f} |")
        print(f"| {'7. Entertainment':<25} : \u09f3 {self.expenses['entertainment']:<16,.2f} |")
        print(f"| {'8. Health':<25} : \u09f3 {self.expenses['health']:<16,.2f} |")
        print(f"| {'9. Others':<25} : \u09f3 {self.expenses['others']:<16,.2f} |")
        print("|" + "-" * (width - 2) + "|")

        values =list(self.expenses.values())
        nonZeroValues=[v for v in values if v>0] 
        if not nonZeroValues:
            print(f"| {'No expenses recorded yet.':<{width - 4}} |")  
        else:
            print(f"| {'Total Expense':<25} : \u09f3 {np.sum(values):<16,.2f} |")
            print(f"| {'Average Expense':<25} : \u09f3 {np.mean(nonZeroValues):<16,.2f} |")
            print(f"| {'Maximum Expense':<25} : \u09f3 {np.max(nonZeroValues):<16,.2f} |")
            print(f"| {'Minimum Expense':<25} : \u09f3 {np.min(nonZeroValues):<16,.2f} |")
        print("-" * width)
    def viewHistory(self): 
        if not os.path.exists(self.dataFile):
            print("No history yet. Add and save some expenses first.")
            return
        try:
            with open(self.dataFile, "r", encoding="utf-8") as f:
                content=f.read()
        except PermissionError:  
            print(f"Could not read history: '{self.dataFile}' is open in another program.")
            return
        if not content.strip(): 
            print("No history yet. Add and save some expenses first.")
        else:
            print(content)
    def saveExpenseData(self):
        recordId=self.getNextId()
        time_tuple=time.localtime()
        date=time.strftime("%m/%d/%Y", time_tuple)
        timee=time.strftime("%I:%M %p", time_tuple)
        width=50


        values= list(self.expenses.values())
        nonZeroValues=[v for v in values if v>0]
        total = np.sum(values)
        average = np.mean(nonZeroValues) if nonZeroValues else 0
        maximum = np.max(nonZeroValues) if nonZeroValues else 0
        minimum = np.min(nonZeroValues) if nonZeroValues else 0
        lines = [
            "=" * width,
            f"| {'Record ID : ' + str(recordId):<{width - 4}} |",
            f"| {'Date      : ' + date:<{width - 4}} |",
            f"| {'Time      : ' + timee:<{width - 4}} |",
            f"| {'Name      : ' + self.name:<{width - 4}} |", "-" * width,
            f"| {'Expense Summary':^{width - 4}} |","-" * width,
            f"| {'1. Food':<25} : {self.expenses['food']:<18,.2f} |",
            f"| {'2. Transportation':<25} : {self.expenses['transportation']:<18,.2f} |",
            f"| {'3. Mobile Bill':<25} : {self.expenses['mobile bill']:<18,.2f} |",
            f"| {'4. Rent':<25} : {self.expenses['rent']:<18,.2f} |",
            f"| {'5. Utilities':<25} : {self.expenses['utilities']:<18,.2f} |",
            f"| {'6. Groceries':<25} : {self.expenses['groceries']:<18,.2f} |",
            f"| {'7. Entertainment':<25} : {self.expenses['entertainment']:<18,.2f} |",
            f"| {'8. Health':<25} : {self.expenses['health']:<18,.2f} |",
            f"| {'9. Others':<25} : {self.expenses['others']:<18,.2f} |",
            "|" + "-" * (width - 2) + "|",
            f"| {'Total Expense':<25} : \u09f3 {total:<16,.2f} |",
            f"| {'Average Expense':<25} : \u09f3 {average:<16,.2f} |",
            f"| {'Maximum Expense':<25} : \u09f3 {maximum:<16,.2f} |",
            f"| {'Minimum Expense':<25} : \u09f3 {minimum:<16,.2f} |", "=" * width,
            "",
        ]
        tempFile = self.dataFile + ".tmp"
        try:
            oldContent = ""
            if os.path.exists(self.dataFile):
                with open(self.dataFile,"r",encoding="utf-8")as f:
                    oldContent=f.read()
            with open(tempFile,"w",encoding="utf-8")as f:
                f.write(oldContent + "\n".join(lines)+"\n")
            os.replace(tempFile, self.dataFile)
        except PermissionError:
            print(f"Could not save: '{self.dataFile}' is open in another program. Please close it and try again.")
            return
        except OSError as e:
            print(f"Could not save record: {e}")
            return
        self.saveNextId(recordId)
        print(f"\n\u2713 Record saved as ID {recordId} in '{self.dataFile}'")

    def run(self):
        line_width=50
        print("-"* line_width)
        print(f"| {'Welcome to your personal expense tracker!':<{line_width - 4}} |")
        time_tuple = time.localtime()
        date = time.strftime("%m/%d/%Y", time_tuple)
        timee = time.strftime("%I:%M %p", time_tuple)
        print(f"| {'Todays Date : ' + date:<{line_width - 4}} |")
        print(f"| {'Todays Time : ' + timee:<{line_width - 4}} |")
        print("-" * line_width)
        self.name=input("\nEnter your name: ").strip()
        print(f"\nWelcome, {self.name}!")
        print("-"*line_width)
        while True: 
            print("\n1 -> Add Expenses")
            print("2 -> View History")
            print("0 -> Exit")
            choice = input("Enter your choice: ").strip()
            if choice=="1":
                self.showMenu()
                self.addExpense()
            elif choice=="2":
                self.viewHistory()
            elif choice=="0":
                print("Goodbye!")
                break
            else:
                print("Please enter 0, 1, or 2.")

def main():
    tracker=ExpenseTracker() 
    try:
        tracker.run()           
    except KeyboardInterrupt:    
        print("\n\nInterrupted by user. Goodbye!")
if __name__ == "__main__":
    main()