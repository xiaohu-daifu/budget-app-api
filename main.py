from fastapi import FastAPI, HTTPException, status
from budget import BudgetApp
from schema import TransactionEntry, TransferEntry
from fastapi.responses import HTMLResponse

app = FastAPI()
budget_app = BudgetApp()


@app.get("/")
def home():
    return "Budget App"

@app.get("/ledger/categories")
def view_categories()-> str:
    """
    View all existing categories
    
    Return: 
        (str): a summary of all existing category names
    """
    output = "Available categories:"
    for category in budget_app.categories.keys():
        output += f" {category}"
    return output

@app.get("/ledger/view", response_class=HTMLResponse)
def view_ledger()-> HTMLResponse:
    """
    Displays a summary of all transactions in all expense categories
    
    Returns:
        HTMLResponse
    """
    output = budget_app.print_ledger()
    return f"<h1 style='text-align: center;'><pre>{output}<pre></h1>"


@app.post("/ledger/categories")
def create_categories(name: str)-> str:
    """
    Create a new category without depositing
    
    Args:
        name (str): desired name for new expense category

    Return:
        (str) confirms creation of category if not duplicate, else returns that category exists already
    """
    if budget_app.category_hunter(name):
        return "Looks like a category of this name already exists!"
    budget_app.deposit(name, 0.0, "category created")
    return f"{name} category successfully created"


@app.post("/ledger/deposit")
def deposit(req: TransactionEntry)-> str:
    """
    Make a depsit in a new or existing expense category

    Args:
        req (TransactionEntry): The transaction request containing:
            - name (str): expense category name
            - amount (float): amount to deposit
            - description (str): description of the transaction
    
    Return:
        (str): confirmation if successful deposit is made
    """
    budget_app.deposit(req.name, req.amount, req.description)
    return f"{req.amount} successfully deposited into {req.name} category"

@app.post("/ledger/withdraw")
def withdraw(req: TransactionEntry)-> str:
    """
    Make a withdrawal from an existing expense categories
    
    Args:
        req (TransactionEntry): The transaction request containing:
            - name (str): expense category name
            - amount (float): amount to withdraw
            - description (str): description of the transaction
    
    Return:
        (str): confirmation if successful withdrawal is made or not
    """
    if budget_app.withdraw(req.name, req.amount, req.description):
        return f"{req.amount} successfully withdrawn from {req.name} category"
    return f"amount not withdrawn from {req.name}"

@app.post("/ledger/transfer")
def transfer(req: TransferEntry)-> str:
    """
    Transfer from one existing expense category to another
    Args:
        req (TransferEntry): The transfer request containing:
            - transfer_from (str): expense category from which transfer is made
            - transfer_to (str): expense category to which transfer is made
            - amount (float): amount to transfer
    
    Return:
        (str): confirmation if successful transfer is made or not
        """
    if budget_app.transfer(req.transfer_from, req.transfer_to, req.amount):
        return f"{req.amount} successfully transferred from {req.transfer_from} to {req.transfer_to}"
    return f"transfer failed"

@app.get("/ledger/balance")
def check_balance(name: str) -> str:
    """
    Checks an existing expense category's balance
    
    Args:
        name (str): expense category name

    Return:
        (str): displays expense category balance if category exists
    """
    balance = budget_app.get_balance(name)
    if balance or balance == 0.0:
        return f"{name} category has {balance} balance"
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Please create a ledger for this category")







    

    

