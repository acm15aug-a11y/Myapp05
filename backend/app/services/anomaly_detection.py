import numpy as np
import pandas as pd
from typing import List, Dict, Optional, Tuple
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.models.models import SalesData, Anomaly
from app.models.schemas import AnomalyCreate
from app.core.config import settings


class AnomalyDetectionService:
    """
    Service for detecting anomalies in sales data using statistical methods.
    """
    
    def __init__(self, db: Session):
        self.db = db
        self.threshold = settings.anomaly_threshold
        self.min_data_points = settings.min_data_points
    
    def detect_anomalies(
        self, 
        region: Optional[str] = None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> List[Dict]:
        """
        Detect anomalies in sales data using statistical analysis.
        """
        # Build query
        query = self.db.query(SalesData)
        
        if region:
            query = query.filter(SalesData.region == region)
        if start_date:
            query = query.filter(SalesData.week_ending >= start_date)
        if end_date:
            query = query.filter(SalesData.week_ending <= end_date)
        
        # Get sales data
        sales_data = query.order_by(SalesData.week_ending).all()
        
        if len(sales_data) < self.min_data_points:
            return []
        
        # Convert to DataFrame for easier analysis
        df = pd.DataFrame([
            {
                'id': item.id,
                'week_ending': item.week_ending,
                'sales_amount': item.sales_amount,
                'region': item.region
            }
            for item in sales_data
        ])
        
        anomalies = []
        
        # Detect outliers using Z-score method
        anomalies.extend(self._detect_zscore_anomalies(df))
        
        # Detect seasonal anomalies (if enough data)
        if len(df) >= 8:  # At least 8 weeks for seasonal analysis
            anomalies.extend(self._detect_seasonal_anomalies(df))
        
        # Detect trend anomalies
        anomalies.extend(self._detect_trend_anomalies(df))
        
        return anomalies
    
    def _detect_zscore_anomalies(self, df: pd.DataFrame) -> List[Dict]:
        """
        Detect anomalies using Z-score statistical method.
        """
        anomalies = []
        
        # Group by region for regional analysis
        for region in df['region'].unique():
            region_data = df[df['region'] == region].copy()
            
            if len(region_data) < self.min_data_points:
                continue
            
            # Calculate Z-scores
            mean_sales = region_data['sales_amount'].mean()
            std_sales = region_data['sales_amount'].std()
            
            if std_sales == 0:  # All values are the same
                continue
            
            region_data['z_score'] = (region_data['sales_amount'] - mean_sales) / std_sales
            
            # Find anomalies
            outliers = region_data[abs(region_data['z_score']) > self.threshold]
            
            for _, row in outliers.iterrows():
                anomaly_type = 'high' if row['z_score'] > 0 else 'low'
                confidence = min(abs(row['z_score']) / self.threshold, 1.0)
                
                anomalies.append({
                    'sales_id': row['id'],
                    'anomaly_score': abs(row['z_score']),
                    'anomaly_type': anomaly_type,
                    'confidence': confidence,
                    'description': f"Sales amount {row['sales_amount']} is {abs(row['z_score']):.2f} standard deviations from the mean ({mean_sales:.2f}) for region {region}"
                })
        
        return anomalies
    
    def _detect_seasonal_anomalies(self, df: pd.DataFrame) -> List[Dict]:
        """
        Detect seasonal anomalies using moving averages.
        """
        anomalies = []
        
        for region in df['region'].unique():
            region_data = df[df['region'] == region].copy().sort_values('week_ending')
            
            if len(region_data) < 8:
                continue
            
            # Calculate 4-week moving average (monthly seasonality)
            region_data['ma_4'] = region_data['sales_amount'].rolling(window=4, center=True).mean()
            
            # Calculate deviation from moving average
            region_data['ma_deviation'] = abs(region_data['sales_amount'] - region_data['ma_4'])
            region_data['ma_deviation_zscore'] = (
                region_data['ma_deviation'] - region_data['ma_deviation'].mean()
            ) / region_data['ma_deviation'].std()
            
            # Find seasonal anomalies
            seasonal_outliers = region_data[
                (region_data['ma_deviation_zscore'] > self.threshold) & 
                (region_data['ma_4'].notna())
            ]
            
            for _, row in seasonal_outliers.iterrows():
                anomalies.append({
                    'sales_id': row['id'],
                    'anomaly_score': row['ma_deviation_zscore'],
                    'anomaly_type': 'pattern',
                    'confidence': min(row['ma_deviation_zscore'] / self.threshold, 1.0),
                    'description': f"Sales pattern anomaly detected for region {region}. Current: {row['sales_amount']}, Expected (4-week avg): {row['ma_4']:.2f}"
                })
        
        return anomalies
    
    def _detect_trend_anomalies(self, df: pd.DataFrame) -> List[Dict]:
        """
        Detect trend-based anomalies using rate of change.
        """
        anomalies = []
        
        for region in df['region'].unique():
            region_data = df[df['region'] == region].copy().sort_values('week_ending')
            
            if len(region_data) < 3:
                continue
            
            # Calculate week-over-week percentage change
            region_data['pct_change'] = region_data['sales_amount'].pct_change()
            
            # Remove infinite values and NaN
            region_data = region_data[region_data['pct_change'].notna()]
            region_data = region_data[~np.isinf(region_data['pct_change'])]
            
            if len(region_data) < 2:
                continue
            
            # Calculate Z-score of percentage changes
            mean_change = region_data['pct_change'].mean()
            std_change = region_data['pct_change'].std()
            
            if std_change == 0:
                continue
            
            region_data['change_zscore'] = (region_data['pct_change'] - mean_change) / std_change
            
            # Find trend anomalies
            trend_outliers = region_data[abs(region_data['change_zscore']) > self.threshold]
            
            for _, row in trend_outliers.iterrows():
                anomaly_type = 'high' if row['change_zscore'] > 0 else 'low'
                
                anomalies.append({
                    'sales_id': row['id'],
                    'anomaly_score': abs(row['change_zscore']),
                    'anomaly_type': f'trend_{anomaly_type}',
                    'confidence': min(abs(row['change_zscore']) / self.threshold, 1.0),
                    'description': f"Unusual {row['pct_change']*100:.1f}% change in sales for region {region}"
                })
        
        return anomalies
    
    def save_anomalies(self, anomalies: List[Dict]) -> List[Anomaly]:
        """
        Save detected anomalies to the database.
        """
        saved_anomalies = []
        
        for anomaly_data in anomalies:
            # Check if anomaly already exists
            existing = self.db.query(Anomaly).filter(
                Anomaly.sales_id == anomaly_data['sales_id'],
                Anomaly.anomaly_type == anomaly_data['anomaly_type']
            ).first()
            
            if not existing:
                anomaly = Anomaly(**anomaly_data)
                self.db.add(anomaly)
                saved_anomalies.append(anomaly)
        
        self.db.commit()
        
        # Refresh objects to get IDs
        for anomaly in saved_anomalies:
            self.db.refresh(anomaly)
        
        return saved_anomalies