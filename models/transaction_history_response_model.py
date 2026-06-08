from typing import Optional, List, Any
from datetime import datetime
from pydantic import BaseModel

class MoneyAmount(BaseModel):
    """Сумма с валютой."""
    amount: float
    currency: int

class Provider(BaseModel):
    """Данные о провайдере."""
    id: int
    shortName: Optional[str] = None
    longName: Optional[str] = None
    logoUrl: Optional[str] = None
    description: Optional[str] = None
    keys: Optional[str] = None
    siteUrl: Optional[str] = None

class Features(BaseModel):
    """Специальные поля features."""
    chequeReady: Optional[bool] = None
    bankDocumentReady: Optional[bool] = None
    bankDocumentAvailable: Optional[bool] = None
    repeatPaymentEnabled: Optional[bool] = None
    favoritePaymentEnabled: Optional[bool] = None
    regularPaymentEnabled: Optional[bool] = None
    chatAvailable: Optional[bool] = None
    greetingCardAttached: Optional[bool] = None

class QiwiTransaction(BaseModel):
    """Объект, описывающий существующую транзакцию в сервисе QIWI Кошелек."""
    txnId: int
    personId: int
    date: datetime
    errorCode: Optional[int] = None
    error: Optional[str] = None
    type: str
    status: str
    statusText: Optional[str] = None
    trmTxnId: Optional[str] = None
    account: Optional[str] = None
    sum: MoneyAmount
    commission: Optional[MoneyAmount] = None
    total: MoneyAmount
    provider: Optional[Provider] = None
    source: Optional[Any] = None
    comment: Optional[str] = None
    currencyRate: Optional[float] = None
    paymentExtras: Optional[List[Any]] = None
    features: Optional[Features] = None
    serviceExtras: Optional[Any] = None
    view: Optional[Any] = None
