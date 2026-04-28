from pydantic import BaseModel, Field

class TransactionBase(BaseModel):
    amount: float = Field(gte = 0.0)
    

class TransactionEntry(TransactionBase):
    name: str= Field(max_length=50)
    description: str = Field(max_length=50)
    
class TransferEntry(TransactionBase):
    transfer_from: str= Field(max_length=50)
    transfer_to: str= Field(max_length=50)

# class TransactResponse(TransactCreate):
#     success: bool

# class LedgerResponse(LedgerBase):
#     balance: float = Field(gte = 0.0)
#     ledger: list