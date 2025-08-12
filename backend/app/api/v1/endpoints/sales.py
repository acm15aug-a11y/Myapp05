from datetime import datetime
from typing import Any, List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.models import SalesData, User
from app.models.schemas import SalesData as SalesDataSchema, SalesDataCreate, SalesDataUpdate
from app.utils.auth import get_current_active_user

router = APIRouter()


@router.get("/", response_model=List[SalesDataSchema])
def read_sales_data(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    region: Optional[str] = Query(None, description="Filter by region"),
    start_date: Optional[datetime] = Query(None, description="Filter from start date"),
    end_date: Optional[datetime] = Query(None, description="Filter to end date"),
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Retrieve sales data with optional filtering.
    """
    query = db.query(SalesData)
    
    if region:
        query = query.filter(SalesData.region == region)
    if start_date:
        query = query.filter(SalesData.week_ending >= start_date)
    if end_date:
        query = query.filter(SalesData.week_ending <= end_date)
    
    sales_data = query.offset(skip).limit(limit).all()
    return sales_data


@router.post("/", response_model=SalesDataSchema)
def create_sales_data(
    *,
    db: Session = Depends(get_db),
    sales_in: SalesDataCreate,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Create new sales data entry.
    """
    sales_data = SalesData(
        week_ending=sales_in.week_ending,
        sales_amount=sales_in.sales_amount,
        region=sales_in.region,
        product_category=sales_in.product_category,
    )
    db.add(sales_data)
    db.commit()
    db.refresh(sales_data)
    return sales_data


@router.get("/{sales_id}", response_model=SalesDataSchema)
def read_sales_data_by_id(
    *,
    db: Session = Depends(get_db),
    sales_id: int,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Get sales data by ID.
    """
    sales_data = db.query(SalesData).filter(SalesData.id == sales_id).first()
    if not sales_data:
        raise HTTPException(status_code=404, detail="Sales data not found")
    return sales_data


@router.put("/{sales_id}", response_model=SalesDataSchema)
def update_sales_data(
    *,
    db: Session = Depends(get_db),
    sales_id: int,
    sales_in: SalesDataUpdate,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Update sales data.
    """
    sales_data = db.query(SalesData).filter(SalesData.id == sales_id).first()
    if not sales_data:
        raise HTTPException(status_code=404, detail="Sales data not found")
    
    sales_data_dict = sales_in.dict(exclude_unset=True)
    for field, value in sales_data_dict.items():
        setattr(sales_data, field, value)
    
    db.add(sales_data)
    db.commit()
    db.refresh(sales_data)
    return sales_data


@router.delete("/{sales_id}")
def delete_sales_data(
    *,
    db: Session = Depends(get_db),
    sales_id: int,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Delete sales data.
    """
    sales_data = db.query(SalesData).filter(SalesData.id == sales_id).first()
    if not sales_data:
        raise HTTPException(status_code=404, detail="Sales data not found")
    
    db.delete(sales_data)
    db.commit()
    return {"ok": True}


@router.get("/regions/", response_model=List[str])
def get_regions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Get list of unique regions.
    """
    regions = db.query(SalesData.region).distinct().all()
    return [region[0] for region in regions if region[0]]