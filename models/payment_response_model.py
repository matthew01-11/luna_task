from typing import Literal, Optional, Dict, Any
from pydantic import BaseModel


class Sum(BaseModel):
    """Сумма платежа."""
    amount: float
    currency: int

class TransactionState(BaseModel):
    """Состояние транзакции в процессинге QIWI Wallet."""
    code: Literal["Accepted"]

class TransactionInfo(BaseModel):
    """Данные о транзакции в процессинге QIWI Wallet."""
    id: str
    state: TransactionState

class PaymentTransactionResponse(BaseModel):
    """Модель ответа при создании платежа в QIWI Wallet."""
    id: float
    terms: str
    fields: Dict[str, Any]
    sum: Sum
    source: str
    comment: Optional[str] = None
    transaction: TransactionInfo
