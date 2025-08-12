import React, { useState } from 'react';
import { useQuery } from 'react-query';
import { 
  ExclamationTriangleIcon, 
  CheckCircleIcon, 
  ClockIcon,
  PlayIcon,
  FunnelIcon 
} from '@heroicons/react/24/outline';
import { anomalyService } from '../services/api';
import { formatDate, formatCurrency, getAnomalyTypeColor, getStatusColor } from '../utils/helpers';
import { Anomaly, AnomalyDetectionRequest } from '../types';

const Anomalies: React.FC = () => {
  const [filters, setFilters] = useState({
    status: '',
    anomaly_type: '',
  });
  const [detectionRequest, setDetectionRequest] = useState<AnomalyDetectionRequest>({});
  const [detecting, setDetecting] = useState(false);

  // Fetch anomalies
  const { data: anomalies = [], isLoading, refetch } = useQuery<Anomaly[]>(
    ['anomalies', filters],
    () => anomalyService.getAnomalies(filters)
  );

  const handleFilterChange = (field: string, value: string) => {
    setFilters(prev => ({ ...prev, [field]: value }));
  };

  const runDetection = async () => {
    setDetecting(true);
    try {
      const result = await anomalyService.detectAnomalies(detectionRequest);
      console.log('Detection result:', result);
      refetch();
    } catch (error) {
      console.error('Error running detection:', error);
    } finally {
      setDetecting(false);
    }
  };

  const acknowledgeAnomaly = async (anomalyId: number) => {
    try {
      await anomalyService.acknowledgeAnomaly(anomalyId);
      refetch();
    } catch (error) {
      console.error('Error acknowledging anomaly:', error);
    }
  };

  const resolveAnomaly = async (anomalyId: number) => {
    try {
      await anomalyService.resolveAnomaly(anomalyId);
      refetch();
    } catch (error) {
      console.error('Error resolving anomaly:', error);
    }
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'active':
        return <ExclamationTriangleIcon className="h-5 w-5 text-red-500" />;
      case 'acknowledged':
        return <ClockIcon className="h-5 w-5 text-yellow-500" />;
      case 'resolved':
        return <CheckCircleIcon className="h-5 w-5 text-green-500" />;
      default:
        return <ExclamationTriangleIcon className="h-5 w-5 text-gray-500" />;
    }
  };

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Anomaly Detection</h1>
          <p className="text-gray-600">Monitor and manage sales data anomalies</p>
        </div>
        <button
          onClick={runDetection}
          disabled={detecting}
          className="bg-indigo-600 text-white px-4 py-2 rounded-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-indigo-500 flex items-center space-x-2 disabled:opacity-50"
        >
          <PlayIcon className="h-5 w-5" />
          <span>{detecting ? 'Detecting...' : 'Run Detection'}</span>
        </button>
      </div>

      {/* Detection Controls */}
      <div className="bg-white shadow rounded-lg p-6">
        <h3 className="text-lg font-medium text-gray-900 mb-4">Detection Parameters</h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Region</label>
            <input
              type="text"
              value={detectionRequest.region || ''}
              onChange={(e) => setDetectionRequest(prev => ({ ...prev, region: e.target.value }))}
              placeholder="Optional: specific region"
              className="w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Start Date</label>
            <input
              type="date"
              value={detectionRequest.start_date || ''}
              onChange={(e) => setDetectionRequest(prev => ({ ...prev, start_date: e.target.value }))}
              className="w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">End Date</label>
            <input
              type="date"
              value={detectionRequest.end_date || ''}
              onChange={(e) => setDetectionRequest(prev => ({ ...prev, end_date: e.target.value }))}
              className="w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            />
          </div>
        </div>
      </div>

      {/* Filters */}
      <div className="bg-white shadow rounded-lg p-6">
        <div className="flex items-center space-x-2 mb-4">
          <FunnelIcon className="h-5 w-5 text-gray-400" />
          <h3 className="text-lg font-medium text-gray-900">Filters</h3>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Status</label>
            <select
              value={filters.status}
              onChange={(e) => handleFilterChange('status', e.target.value)}
              className="w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            >
              <option value="">All Statuses</option>
              <option value="active">Active</option>
              <option value="acknowledged">Acknowledged</option>
              <option value="resolved">Resolved</option>
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Anomaly Type</label>
            <select
              value={filters.anomaly_type}
              onChange={(e) => handleFilterChange('anomaly_type', e.target.value)}
              className="w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            >
              <option value="">All Types</option>
              <option value="high">High</option>
              <option value="low">Low</option>
              <option value="pattern">Pattern</option>
              <option value="trend_high">Trend High</option>
              <option value="trend_low">Trend Low</option>
            </select>
          </div>
        </div>
      </div>

      {/* Anomalies List */}
      <div className="bg-white shadow rounded-lg overflow-hidden">
        <div className="px-6 py-4 border-b border-gray-200">
          <h3 className="text-lg font-medium text-gray-900">
            Detected Anomalies ({anomalies.length} total)
          </h3>
        </div>
        <div className="divide-y divide-gray-200">
          {anomalies.length > 0 ? (
            anomalies.map((anomaly) => (
              <div key={anomaly.id} className="p-6 hover:bg-gray-50">
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <div className="flex items-center space-x-3 mb-2">
                      {getStatusIcon(anomaly.status)}
                      <span className={`anomaly-badge ${getAnomalyTypeColor(anomaly.anomaly_type)}`}>
                        {anomaly.anomaly_type.replace('_', ' ').toUpperCase()}
                      </span>
                      <span className={`status-badge ${getStatusColor(anomaly.status)}`}>
                        {anomaly.status.toUpperCase()}
                      </span>
                    </div>
                    
                    <p className="text-gray-900 mb-2">{anomaly.description}</p>
                    
                    <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm text-gray-600">
                      <div>
                        <span className="font-medium">Anomaly Score:</span>
                        <span className="ml-1">{anomaly.anomaly_score.toFixed(2)}</span>
                      </div>
                      <div>
                        <span className="font-medium">Confidence:</span>
                        <span className="ml-1">{(anomaly.confidence * 100).toFixed(0)}%</span>
                      </div>
                      <div>
                        <span className="font-medium">Detected:</span>
                        <span className="ml-1">{formatDate(anomaly.detected_at)}</span>
                      </div>
                      {anomaly.sales_data && (
                        <div>
                          <span className="font-medium">Sales Amount:</span>
                          <span className="ml-1">{formatCurrency(anomaly.sales_data.sales_amount)}</span>
                        </div>
                      )}
                    </div>
                    
                    {anomaly.sales_data && (
                      <div className="mt-2 text-sm text-gray-600">
                        <span className="font-medium">Sales Data:</span>
                        <span className="ml-1">
                          Week ending {formatDate(anomaly.sales_data.week_ending)} | 
                          Region: {anomaly.sales_data.region}
                          {anomaly.sales_data.product_category && ` | Category: ${anomaly.sales_data.product_category}`}
                        </span>
                      </div>
                    )}
                  </div>
                  
                  <div className="flex space-x-2 ml-4">
                    {anomaly.status === 'active' && (
                      <button
                        onClick={() => acknowledgeAnomaly(anomaly.id)}
                        className="bg-yellow-600 text-white px-3 py-1 text-sm rounded-md hover:bg-yellow-700 focus:outline-none focus:ring-2 focus:ring-yellow-500"
                      >
                        Acknowledge
                      </button>
                    )}
                    {(anomaly.status === 'active' || anomaly.status === 'acknowledged') && (
                      <button
                        onClick={() => resolveAnomaly(anomaly.id)}
                        className="bg-green-600 text-white px-3 py-1 text-sm rounded-md hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-green-500"
                      >
                        Resolve
                      </button>
                    )}
                  </div>
                </div>
              </div>
            ))
          ) : (
            <div className="px-6 py-12 text-center text-gray-500">
              <ExclamationTriangleIcon className="mx-auto h-12 w-12 text-gray-400 mb-4" />
              <p className="text-lg font-medium mb-2">No anomalies found</p>
              <p>Try running anomaly detection or adjusting your filters.</p>
            </div>
          )}
        </div>
      </div>

      {/* Summary Stats */}
      {anomalies.length > 0 && (
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Anomaly Summary</h3>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
            <div className="text-center">
              <p className="text-2xl font-bold text-red-600">
                {anomalies.filter(a => a.status === 'active').length}
              </p>
              <p className="text-sm text-gray-600">Active</p>
            </div>
            <div className="text-center">
              <p className="text-2xl font-bold text-yellow-600">
                {anomalies.filter(a => a.status === 'acknowledged').length}
              </p>
              <p className="text-sm text-gray-600">Acknowledged</p>
            </div>
            <div className="text-center">
              <p className="text-2xl font-bold text-green-600">
                {anomalies.filter(a => a.status === 'resolved').length}
              </p>
              <p className="text-sm text-gray-600">Resolved</p>
            </div>
            <div className="text-center">
              <p className="text-2xl font-bold text-indigo-600">
                {(anomalies.reduce((sum, a) => sum + a.confidence, 0) / anomalies.length * 100).toFixed(0)}%
              </p>
              <p className="text-sm text-gray-600">Avg Confidence</p>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default Anomalies;