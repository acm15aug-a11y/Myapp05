export interface User {
  id: number;
  email: string;
  full_name?: string;
  is_active: boolean;
  is_superuser: boolean;
  created_at: string;
}

export interface SalesData {
  id: number;
  week_ending: string;
  sales_amount: number;
  region: string;
  product_category?: string;
  created_at: string;
}

export interface Anomaly {
  id: number;
  sales_id: number;
  anomaly_score: number;
  anomaly_type: string;
  confidence: number;
  description?: string;
  status: 'active' | 'acknowledged' | 'resolved';
  detected_at: string;
  acknowledged_at?: string;
  acknowledged_by?: number;
  sales_data?: SalesData;
}

export interface AnomalyDetectionRequest {
  region?: string;
  start_date?: string;
  end_date?: string;
}

export interface AnomalyDetectionResponse {
  total_records_analyzed: number;
  anomalies_detected: number;
  anomalies: Anomaly[];
}

export interface AnomalyStats {
  total_anomalies: number;
  active_anomalies: number;
  acknowledged_anomalies: number;
  resolved_anomalies: number;
  anomaly_types: { type: string; count: number }[];
}

export interface LoginRequest {
  username: string;
  password: string;
}

export interface LoginResponse {
  access_token: string;
  token_type: string;
}