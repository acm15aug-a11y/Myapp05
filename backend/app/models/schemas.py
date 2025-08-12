from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, EmailStr


class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None


class UserCreate(UserBase):
    password: str


class UserUpdate(UserBase):
    password: Optional[str] = None


class User(UserBase):
    id: int
    is_active: bool
    is_superuser: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None


class SalesDataBase(BaseModel):
    week_ending: datetime
    sales_amount: float
    region: str
    product_category: Optional[str] = None


class SalesDataCreate(SalesDataBase):
    pass


class SalesDataUpdate(BaseModel):
    week_ending: Optional[datetime] = None
    sales_amount: Optional[float] = None
    region: Optional[str] = None
    product_category: Optional[str] = None


class SalesData(SalesDataBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class AnomalyBase(BaseModel):
    anomaly_score: float
    anomaly_type: str
    confidence: float
    description: Optional[str] = None
    status: str = "active"


class AnomalyCreate(AnomalyBase):
    sales_id: int


class Anomaly(AnomalyBase):
    id: int
    sales_id: int
    detected_at: datetime
    acknowledged_at: Optional[datetime] = None
    acknowledged_by: Optional[int] = None
    sales_data: Optional[SalesData] = None
    
    class Config:
        from_attributes = True


class AnomalyDetectionRequest(BaseModel):
    region: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None


class AnomalyDetectionResponse(BaseModel):
    total_records_analyzed: int
    anomalies_detected: int
    anomalies: List[Anomaly]