import React, { useState, useEffect } from 'react';
import { useQuery } from 'react-query';
import {
  ChartBarIcon,
  ExclamationTriangleIcon,
  TrendingUpIcon,
  TrendingDownIcon,
} from '@heroicons/react/24/outline';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, BarChart, Bar, PieChart, Pie, Cell } from 'recharts';
import { salesService, anomalyService } from '../services/api';
import { formatCurrency, formatDate, getAnomalyTypeColor, getStatusColor } from '../utils/helpers';
import { SalesData, Anomaly, AnomalyStats } from '../types';

const Dashboard: React.FC = () => {
  const [dateRange, setDateRange] = useState(30); // Days

  // Fetch sales data
  const { data: salesData = [], isLoading: salesLoading } = useQuery<SalesData[]>(
    ['salesData', dateRange],
    () => {
      const endDate = new Date();
      const startDate = new Date();
      startDate.setDate(startDate.getDate() - dateRange);
      
      return salesService.getSalesData({
        start_date: startDate.toISOString(),
        end_date: endDate.toISOString(),
      });
    }
  );

  // Fetch recent anomalies
  const { data: anomalies = [], isLoading: anomaliesLoading } = useQuery<Anomaly[]>(
    'recentAnomalies',
    () => anomalyService.getAnomalies({ limit: 10, status: 'active' })
  );

  // Fetch anomaly stats
  const { data: anomalyStats, isLoading: statsLoading } = useQuery<AnomalyStats>(
    'anomalyStats',
    () => anomalyService.getAnomalyStats()
  );

  // Trigger anomaly detection
  const [detectingAnomalies, setDetectingAnomalies] = useState(false);

  const runAnomalyDetection = async () => {
    setDetectingAnomalies(true);
    try {
      await anomalyService.detectAnomalies({});
      // Refresh data
      window.location.reload();
    } catch (error) {
      console.error('Error detecting anomalies:', error);
    } finally {
      setDetectingAnomalies(false);
    }
  };

  // Calculate metrics
  const totalSales = salesData.reduce((sum, item) => sum + item.sales_amount, 0);
  const avgSales = salesData.length > 0 ? totalSales / salesData.length : 0;
  
  // Prepare chart data
  const chartData = salesData
    .sort((a, b) => new Date(a.week_ending).getTime() - new Date(b.week_ending).getTime())
    .map(item => ({
      date: formatDate(item.week_ending),
      sales: item.sales_amount,
      region: item.region,
    }));

  // Prepare region data
  const regionData = salesData.reduce((acc, item) => {
    acc[item.region] = (acc[item.region] || 0) + item.sales_amount;
    return acc;
  }, {} as Record<string, number>);

  const regionChartData = Object.entries(regionData).map(([region, sales]) => ({
    region,
    sales,
  }));

  // Prepare anomaly type data
  const anomalyTypeData = anomalyStats?.anomaly_types.map(item => ({
    type: item.type,
    count: item.count,
  })) || [];

  const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#8884D8'];

  if (salesLoading || anomaliesLoading || statsLoading) {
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
          <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
          <p className="text-gray-600">Overview of sales data and anomaly detection</p>
        </div>
        <div className="flex space-x-4">
          <select
            value={dateRange}
            onChange={(e) => setDateRange(Number(e.target.value))}
            className="border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-indigo-500"
          >
            <option value={7}>Last 7 days</option>
            <option value={30}>Last 30 days</option>
            <option value={90}>Last 90 days</option>
          </select>
          <button
            onClick={runAnomalyDetection}
            disabled={detectingAnomalies}
            className="bg-indigo-600 text-white px-4 py-2 rounded-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-indigo-500 disabled:opacity-50"
          >
            {detectingAnomalies ? 'Detecting...' : 'Run Detection'}
          </button>
        </div>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <div className="bg-white overflow-hidden shadow rounded-lg">
          <div className="p-5">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <ChartBarIcon className="h-6 w-6 text-gray-400" />
              </div>
              <div className="ml-5 w-0 flex-1">
                <dl>
                  <dt className="text-sm font-medium text-gray-500 truncate">
                    Total Sales
                  </dt>
                  <dd className="text-lg font-medium text-gray-900">
                    {formatCurrency(totalSales)}
                  </dd>
                </dl>
              </div>
            </div>
          </div>
        </div>

        <div className="bg-white overflow-hidden shadow rounded-lg">
          <div className="p-5">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <TrendingUpIcon className="h-6 w-6 text-gray-400" />
              </div>
              <div className="ml-5 w-0 flex-1">
                <dl>
                  <dt className="text-sm font-medium text-gray-500 truncate">
                    Average Sales
                  </dt>
                  <dd className="text-lg font-medium text-gray-900">
                    {formatCurrency(avgSales)}
                  </dd>
                </dl>
              </div>
            </div>
          </div>
        </div>

        <div className="bg-white overflow-hidden shadow rounded-lg">
          <div className="p-5">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <ExclamationTriangleIcon className="h-6 w-6 text-red-400" />
              </div>
              <div className="ml-5 w-0 flex-1">
                <dl>
                  <dt className="text-sm font-medium text-gray-500 truncate">
                    Active Anomalies
                  </dt>
                  <dd className="text-lg font-medium text-gray-900">
                    {anomalyStats?.active_anomalies || 0}
                  </dd>
                </dl>
              </div>
            </div>
          </div>
        </div>

        <div className="bg-white overflow-hidden shadow rounded-lg">
          <div className="p-5">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <TrendingDownIcon className="h-6 w-6 text-gray-400" />
              </div>
              <div className="ml-5 w-0 flex-1">
                <dl>
                  <dt className="text-sm font-medium text-gray-500 truncate">
                    Total Anomalies
                  </dt>
                  <dd className="text-lg font-medium text-gray-900">
                    {anomalyStats?.total_anomalies || 0}
                  </dd>
                </dl>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Sales Trend */}
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Sales Trend</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="date" />
                <YAxis />
                <Tooltip formatter={(value) => [formatCurrency(Number(value)), 'Sales']} />
                <Legend />
                <Line type="monotone" dataKey="sales" stroke="#8884d8" strokeWidth={2} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Sales by Region */}
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Sales by Region</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={regionChartData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="region" />
                <YAxis />
                <Tooltip formatter={(value) => [formatCurrency(Number(value)), 'Sales']} />
                <Bar dataKey="sales" fill="#8884d8" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {/* Anomaly Types Chart and Recent Anomalies */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Anomaly Types */}
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Anomaly Types</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={anomalyTypeData}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ type, percent }) => `${type} ${(percent * 100).toFixed(0)}%`}
                  outerRadius={80}
                  fill="#8884d8"
                  dataKey="count"
                >
                  {anomalyTypeData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Recent Anomalies */}
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Recent Anomalies</h3>
          <div className="space-y-3 max-h-64 overflow-y-auto">
            {anomalies.length > 0 ? (
              anomalies.map((anomaly) => (
                <div key={anomaly.id} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <div>
                    <div className="flex items-center space-x-2">
                      <span className={`anomaly-badge ${getAnomalyTypeColor(anomaly.anomaly_type)}`}>
                        {anomaly.anomaly_type}
                      </span>
                      <span className={`status-badge ${getStatusColor(anomaly.status)}`}>
                        {anomaly.status}
                      </span>
                    </div>
                    <p className="text-sm text-gray-600 mt-1">{anomaly.description}</p>
                    <p className="text-xs text-gray-500">
                      Detected: {formatDate(anomaly.detected_at)} | 
                      Score: {anomaly.anomaly_score.toFixed(2)} | 
                      Confidence: {(anomaly.confidence * 100).toFixed(0)}%
                    </p>
                  </div>
                </div>
              ))
            ) : (
              <p className="text-gray-500 text-center py-8">No active anomalies found</p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;