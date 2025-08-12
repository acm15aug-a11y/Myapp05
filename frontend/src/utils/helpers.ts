export const formatDate = (dateString: string): string => {
  return new Date(dateString).toLocaleDateString();
};

export const formatCurrency = (amount: number): string => {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
  }).format(amount);
};

export const formatPercentage = (value: number): string => {
  return `${(value * 100).toFixed(1)}%`;
};

export const getAnomalyTypeColor = (type: string): string => {
  switch (type) {
    case 'high':
      return 'text-red-600 bg-red-100';
    case 'low':
      return 'text-blue-600 bg-blue-100';
    case 'pattern':
      return 'text-yellow-600 bg-yellow-100';
    case 'trend_high':
      return 'text-orange-600 bg-orange-100';
    case 'trend_low':
      return 'text-purple-600 bg-purple-100';
    default:
      return 'text-gray-600 bg-gray-100';
  }
};

export const getStatusColor = (status: string): string => {
  switch (status) {
    case 'active':
      return 'text-red-600 bg-red-100';
    case 'acknowledged':
      return 'text-yellow-600 bg-yellow-100';
    case 'resolved':
      return 'text-green-600 bg-green-100';
    default:
      return 'text-gray-600 bg-gray-100';
  }
};

export const debounce = <T extends (...args: any[]) => any>(
  func: T,
  wait: number
): ((...args: Parameters<T>) => void) => {
  let timeout: NodeJS.Timeout;
  return (...args: Parameters<T>) => {
    clearTimeout(timeout);
    timeout = setTimeout(() => func(...args), wait);
  };
};