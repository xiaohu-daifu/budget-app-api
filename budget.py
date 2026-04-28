from typing import Any, Optional




class BudgetApp:
    class Category:
        def __init__(self, name):
            self.name: str = name
            self.amount: float = 0.00

    def __init__(self):
        self.categories: dict[str, Any] = {}
        self.ledger: list[dict] = []

    def get_or_create_category(self, name: str):
        key = name.strip().lower()
        if key not in self.categories:
            self.categories[key] = self.Category(key)     
        return self.categories[key]
    
    def category_hunter(self, name: str):
        key = name.strip().lower()
        category_obj = self.categories.get(key)
        return category_obj 
        
    def deposit(self, name: str, amount: float, description: str = ""):
        category_obj = self.get_or_create_category(name)
        category_obj.amount += amount

        self.ledger.append(
                {'amount': amount, 'description': description}
            )

    def withdraw(self, name: str, amount: float, description: str) -> bool:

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
  
        category_obj = self.category_hunter(name)  
        if category_obj:
            return category_obj.amount
  

        
    def transfer(self, from_category: str, to_category: str, amount: float) -> bool:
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
                    