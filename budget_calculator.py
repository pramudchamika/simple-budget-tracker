"""
Simple Budget Tracker
Calculates remaining budget after expenses
Designed to work with UI frameworks (tkinter, PyQt, web UI, etc.)
"""

class BudgetTracker:
    """Handles budget calculations and expense tracking"""
    
    def __init__(self):
        """Initialize the budget tracker"""
        self.total_budget = 0
        self.expenses = []
        self.remaining_balance = 0
    
    def set_budget(self, amount):
        """
        Set the total monthly budget
        
        Args:
            amount (float): Total monthly budget
            
        Returns:
            dict: Status message and validity
        """
        try:
            amount = float(amount)
            if amount < 0:
                return {"success": False, "message": "Budget cannot be negative"}
            self.total_budget = amount
            self.expenses = []  # Reset expenses when new budget is set
            self.remaining_balance = amount
            return {"success": True, "message": f"Budget set to ${amount:.2f}"}
        except ValueError:
            return {"success": False, "message": "Invalid budget amount"}
    
    def add_expense(self, description, amount):
        """
        Add an expense to the tracker
        
        Args:
            description (str): Description of the expense
            amount (float): Amount spent
            
        Returns:
            dict: Status message, validity, updated balance, and warning (if any)
        """
        try:
            amount = float(amount)
            if amount < 0:
                return {"success": False, "message": "Expense cannot be negative"}
            if not self.total_budget:
                return {"success": False, "message": "Please set a budget first"}
            
            self.expenses.append({"description": description, "amount": amount})
            self.remaining_balance = self.total_budget - sum(e["amount"] for e in self.expenses)
            
            result = {
                "success": True,
                "message": f"Added expense: {description} - ${amount:.2f}",
                "remaining": self.remaining_balance
            }
            
            # Check for low balance warning
            warning = self.check_balance_warning()
            if warning["has_warning"]:
                result["warning"] = warning["message"]
            
            return result
        except ValueError:
            return {"success": False, "message": "Invalid expense amount"}
    
    def get_summary(self):
        """
        Get a summary of the budget
        
        Returns:
            dict: Budget summary with all details and warning status
        """
        total_expenses = sum(e["amount"] for e in self.expenses)
        summary = {
            "total_budget": self.total_budget,
            "total_expenses": total_expenses,
            "remaining_balance": self.remaining_balance,
            "expenses_list": self.expenses,
            "expense_count": len(self.expenses)
        }
        
        # Add warning if balance is low
        warning = self.check_balance_warning()
        if warning["has_warning"]:
            summary["warning"] = warning["message"]
        
        return summary
    
    def get_remaining_balance(self):
        """Get the current remaining balance"""
        return self.remaining_balance
    
    def check_balance_warning(self):
        """
        Check if balance is below warning threshold (500 LKR)
        
        Returns:
            dict: Warning status and message
        """
        if self.remaining_balance < 500:
            warning_msg = f"⚠️  Warning: Low Funds - Remaining Balance: ${self.remaining_balance:.2f}"
            print(warning_msg)
            return {"has_warning": True, "message": warning_msg}
        return {"has_warning": False, "message": ""}
    
    def remove_expense(self, index):
        """
        Remove an expense from the tracker
        
        Args:
            index (int): Index of the expense to remove
            
        Returns:
            dict: Status message and updated balance
        """
        try:
            if 0 <= index < len(self.expenses):
                removed = self.expenses.pop(index)
                self.remaining_balance = self.total_budget - sum(e["amount"] for e in self.expenses)
                result = {
                    "success": True,
                    "message": f"Removed: {removed['description']} - ${removed['amount']:.2f}",
                    "remaining": self.remaining_balance
                }
                
                # Check if warning still exists
                warning = self.check_balance_warning()
                if warning["has_warning"]:
                    result["warning"] = warning["message"]
                
                return result
            else:
                return {"success": False, "message": "Invalid expense index"}
        except Exception as e:
            return {"success": False, "message": str(e)}
    
    def clear_all(self):
        """Clear all data and reset tracker"""
        self.total_budget = 0
        self.expenses = []
        self.remaining_balance = 0
        return {"success": True, "message": "All data cleared"}


# Example usage (console version)
if __name__ == "__main__":
    tracker = BudgetTracker()
    
    # Set budget
    print("=" * 50)
    print("SIMPLE BUDGET TRACKER")
    print("=" * 50)
    
    while True:
        budget_input = input("\nEnter your monthly budget (LKR): ").strip()
        if budget_input.lower() == "done":
            print("Exiting program.")
            break
            
        result = tracker.set_budget(budget_input)
        if result["success"]:
            print(f"✓ {result['message']}")
            break
        else:
            print(f"✗ {result['message']}")
    
    # Add multiple expenses
    if tracker.total_budget > 0:
        print("\n" + "=" * 50)
        print("ADD YOUR EXPENSES")
        print("(Type 'done' to finish)")
        print("=" * 50)
        
        while True:
            print("\n--- New Expense ---")
            description = input("Expense description (or 'done' to finish): ").strip()
            
            if description.lower() == "done":
                print("\n✓ Finished adding expenses")
                break
            
            if not description:
                print("✗ Please enter a valid description")
                continue
            
            amount_input = input("Amount (LKR): ").strip()
            
            result = tracker.add_expense(description, amount_input)
            if result["success"]:
                print(f"✓ {result['message']}")
                print(f"  Remaining Balance: ${result['remaining']:.2f}")
                
                # Check for low funds warning (< 500 LKR)
                if result['remaining'] < 500:
                    print("  ⚠️  WARNING: Low Funds")
            else:
                print(f"✗ {result['message']}")
        
        # Display final summary
        summary = tracker.get_summary()
        print("\n" + "=" * 50)
        print("BUDGET SUMMARY")
        print("=" * 50)
        print(f"Total Budget:      ${summary['total_budget']:.2f} LKR")
        print(f"Total Expenses:    ${summary['total_expenses']:.2f} LKR")
        print(f"Remaining Balance: ${summary['remaining_balance']:.2f} LKR")
        
        if summary['remaining_balance'] < 500:
            print("\n⚠️  WARNING: Low Funds (Below 500 LKR)")
        
        if summary['expenses_list']:
            print("\nEXPENSE BREAKDOWN:")
            for i, expense in enumerate(summary['expenses_list'], 1):
                print(f"  {i}. {expense['description']:<20} ${expense['amount']:>8.2f} LKR")
        print("=" * 50)
