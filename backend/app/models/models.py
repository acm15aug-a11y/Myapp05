from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base


class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class SalesData(Base):
    __tablename__ = "sales_data"
    
    id = Column(Integer, primary_key=True, index=True)
    week_ending = Column(DateTime, nullable=False, index=True)
    sales_amount = Column(Float, nullable=False)
    region = Column(String, nullable=False, index=True)
    product_category = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationship to anomalies
    anomalies = relationship("Anomaly", back_populates="sales_data")


class Anomaly(Base):
    __tablename__ = "anomalies"
    
    id = Column(Integer, primary_key=True, index=True)
    sales_id = Column(Integer, ForeignKey("sales_data.id"), nullable=False)
    anomaly_score = Column(Float, nullable=False)
    anomaly_type = Column(String, nullable=False)  # 'high', 'low', 'pattern'
    confidence = Column(Float, nullable=False)
    description = Column(Text)
    status = Column(String, default="active")  # 'active', 'acknowledged', 'resolved'
    detected_at = Column(DateTime(timezone=True), server_default=func.now())
    acknowledged_at = Column(DateTime(timezone=True))
    acknowledged_by = Column(Integer, ForeignKey("users.id"))
    
    # Relationships
    sales_data = relationship("SalesData", back_populates="anomalies")
    acknowledged_by_user = relationship("User")