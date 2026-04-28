from typing import Any, Optional




class BudgetApp:
    """
    Tracks deposits, withdrawals, transfers across individual expense categories.
    The entire budget app shares one common ledger with entries from all the expense categories.
    """
    class Category:
        """
        Stores name and sub-total for each individual expense category
        """
        def __init__(self, name):
            self.name: str = name
            self.amount: float = 0.00

    def __init__(self):
        self.categories: dict[str, Any] = {}
        self.ledger: list[dict] = []

    def _get_or_create_category(self, name: str):
        """
        To create an expense category if not already present

        Args:
            name (str): expense category name
            
        Returns:
            categories[key]: The Category instance associated with the key.
        """
        key = name.strip().lower()
        if key not in self.categories:
            self.categories[key] = self.Category(key)     
        return self.categories[key]
    
    def category_hunter(self, name: str):
        """
        To retrieve a category object

        Args:
            name (str): expense category name
            
        Returns:
            categories[key]: The Category instance associated with the key.
        """
        key = name.strip().lower()
        category_obj = self.categories.get(key)
        return category_obj 
        
    def deposit(self, name: str, amount: float, description: str = ""):
        """
        To make a deposit within an expense category

        Args:
            name (str): expense category name
            amount (float): amount transacted
            description (str): details of transacrion purpose for ledger
        """
        category_obj = self._get_or_create_category(name)
        category_obj.amount += amount

        self.ledger.append(
                {'amount': amount, 'description': description}
            )

    def withdraw(self, name: str, amount: float, description: str) -> bool:
        """
        To make a withdrawal from an existing expense category

        Args:
            name (str): expense category name
            amount (float): amount transacted
            description (str): details of transacrion purpose for ledger
        
        Returns:
            (bool): True if withdrawal successful, else False
        """

        category_obj = self.category_hunter(name)        
        if category_obj:    
            if category_obj.amount - amount >= 0:
                category_obj.amount -= amount
                self.ledger.append(
                    {'amount': -amount, 'description': description}
                    )
                return True
        
        return False

    def get_balance(self, name) -> float | None:
        """
        To check the balance for an existing expense category.

        Args:
            name (str): expense category name
        
        Return:
            (float): if expense category exists | (None): if expense category doesn't exist
        """
        category_obj = self.category_hunter(name)  
        if category_obj:
            return category_obj.amount
  

        
    def transfer(self, from_category: str, to_category: str, amount: float) -> bool:
        """
        To make a transfer from an existing expense category to an existing expense category

        Args:
            from_category (str): expense category from which transfer is being made
            to_category (str): expense category to which transfer is directed
            amount (float): amount transacted
        
        Returns:
            (bool): True if transfer successful, else False
        """
        from_category_obj = self.category_hunter(from_category)  
        to_category_obj = self.category_hunter(to_category)  

        if from_category_obj and to_category_obj:
            if from_category_obj.amount - amount < 0:
                return False
            
            from_category_obj.amount -= amount
            to_category_obj.amount += amount
            self.ledger.append({"amount": -amount, "description": f"Transfer to {to_category}"})
            self.ledger.append({"amount": amount, "description": f"Transfer from {from_category}"})

            return True


    def print_ledger(self)-> str:
        """
        Displays a user-friendly summary of entire budget app ledger 

        Returns:
            (str): a list of all transactions from all categories with a grand total
        """
        title = "*" * 12 + "Ledger" + "*" * 12
        lines = [title]
        
        for dic in self.ledger:
            dic.get("description")
            description = dic.get("description")
            amount = f"{dic.get('amount'):.2f}"
            len_d = len(description)
            len_a = len(amount)
            if len_d <= 23:
                body = description + " " * (30 - len_d - len_a) + amount
                lines.append(body)
            else:
                body = description[:23] + " " * (30 - 23 - len_a) + amount
                lines.append(body) 
        
        # Total
        total = 0
        for category in self.categories.keys():
            total += self.get_balance(category)
        lines.append(f"Total: {total:.2f}")
        lines.append("*" * 30)

        output = "<br>".join(lines)
        return output
                    