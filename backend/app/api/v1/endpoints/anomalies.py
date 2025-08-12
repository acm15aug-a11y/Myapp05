from datetime import datetime
from typing import Any, List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.models import Anomaly, User
from app.models.schemas import (
    Anomaly as AnomalySchema,
    AnomalyDetectionRequest,
    AnomalyDetectionResponse
)
from app.services.anomaly_detection import AnomalyDetectionService
from app.utils.auth import get_current_active_user

router = APIRouter()


@router.get("/", response_model=List[AnomalySchema])
def read_anomalies(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = Query(None, description="Filter by status (active, acknowledged, resolved)"),
    anomaly_type: Optional[str] = Query(None, description="Filter by anomaly type"),
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Retrieve anomalies with optional filtering.
    """
    query = db.query(Anomaly)
    
    if status:
        query = query.filter(Anomaly.status == status)
    if anomaly_type:
        query = query.filter(Anomaly.anomaly_type == anomaly_type)
    
    anomalies = query.order_by(Anomaly.detected_at.desc()).offset(skip).limit(limit).all()
    return anomalies


@router.post("/detect", response_model=AnomalyDetectionResponse)
def detect_anomalies(
    *,
    db: Session = Depends(get_db),
    detection_request: AnomalyDetectionRequest,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Run anomaly detection on sales data.
    """
    detection_service = AnomalyDetectionService(db)
    
    # Detect anomalies
    detected_anomalies = detection_service.detect_anomalies(
        region=detection_request.region,
        start_date=detection_request.start_date,
        end_date=detection_request.end_date
    )
    
    # Save new anomalies to database
    saved_anomalies = detection_service.save_anomalies(detected_anomalies)
    
    # Get total records analyzed
    query = db.query(db.func.count(db.text('sales_data.id'))).select_from(db.text('sales_data'))
    if detection_request.region:
        query = query.filter(db.text(f"sales_data.region = '{detection_request.region}'"))
    if detection_request.start_date:
        query = query.filter(db.text(f"sales_data.week_ending >= '{detection_request.start_date}'"))
    if detection_request.end_date:
        query = query.filter(db.text(f"sales_data.week_ending <= '{detection_request.end_date}'"))
    
    total_records = query.scalar() or 0
    
    return AnomalyDetectionResponse(
        total_records_analyzed=total_records,
        anomalies_detected=len(saved_anomalies),
        anomalies=saved_anomalies
    )


@router.get("/{anomaly_id}", response_model=AnomalySchema)
def read_anomaly(
    *,
    db: Session = Depends(get_db),
    anomaly_id: int,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Get anomaly by ID.
    """
    anomaly = db.query(Anomaly).filter(Anomaly.id == anomaly_id).first()
    if not anomaly:
        raise HTTPException(status_code=404, detail="Anomaly not found")
    return anomaly


@router.put("/{anomaly_id}/acknowledge")
def acknowledge_anomaly(
    *,
    db: Session = Depends(get_db),
    anomaly_id: int,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Acknowledge an anomaly.
    """
    anomaly = db.query(Anomaly).filter(Anomaly.id == anomaly_id).first()
    if not anomaly:
        raise HTTPException(status_code=404, detail="Anomaly not found")
    
    anomaly.status = "acknowledged"
    anomaly.acknowledged_at = datetime.utcnow()
    anomaly.acknowledged_by = current_user.id
    
    db.add(anomaly)
    db.commit()
    db.refresh(anomaly)
    
    return {"ok": True, "message": "Anomaly acknowledged"}


@router.put("/{anomaly_id}/resolve")
def resolve_anomaly(
    *,
    db: Session = Depends(get_db),
    anomaly_id: int,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Resolve an anomaly.
    """
    anomaly = db.query(Anomaly).filter(Anomaly.id == anomaly_id).first()
    if not anomaly:
        raise HTTPException(status_code=404, detail="Anomaly not found")
    
    anomaly.status = "resolved"
    if not anomaly.acknowledged_at:
        anomaly.acknowledged_at = datetime.utcnow()
        anomaly.acknowledged_by = current_user.id
    
    db.add(anomaly)
    db.commit()
    db.refresh(anomaly)
    
    return {"ok": True, "message": "Anomaly resolved"}


@router.get("/stats/summary")
def get_anomaly_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Get anomaly statistics summary.
    """
    total_anomalies = db.query(Anomaly).count()
    active_anomalies = db.query(Anomaly).filter(Anomaly.status == "active").count()
    acknowledged_anomalies = db.query(Anomaly).filter(Anomaly.status == "acknowledged").count()
    resolved_anomalies = db.query(Anomaly).filter(Anomaly.status == "resolved").count()
    
    # Get anomalies by type
    anomaly_types = db.query(
        Anomaly.anomaly_type,
        db.func.count(Anomaly.id).label('count')
    ).group_by(Anomaly.anomaly_type).all()
    
    return {
        "total_anomalies": total_anomalies,
        "active_anomalies": active_anomalies,
        "acknowledged_anomalies": acknowledged_anomalies,
        "resolved_anomalies": resolved_anomalies,
        "anomaly_types": [{"type": t[0], "count": t[1]} for t in anomaly_types]
    }