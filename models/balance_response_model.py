from typing import List, Optional
from pydantic import BaseModel


class TypeInfo(BaseModel):
    """Сведения о типе счета."""
    id: str
    title: str

class BalanceInfo(BaseModel):
    """Сведения о балансе счета.
    Если объект пустой, amount и currency могут отсутствовать.
    """
    amount: Optional[int | float] = None
    currency: Optional[int] = None

class Account(BaseModel):
    """Информация об одном счете."""
    alias: str
    fsAlias: str
    bankAlias: str
    title: str
    hasBalance: bool
    currency: int
    type: TypeInfo
    balance: BalanceInfo

class QiwiAccountsResponse(BaseModel):
    """Корневая модель ответа API QIWI с массивом счетов."""
    accounts: List[Account]
