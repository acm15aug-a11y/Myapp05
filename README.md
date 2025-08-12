# Anomaly Detection System

A comprehensive system for detecting anomalies in weekly sales data with real-time alerts and data visualization.

## Features

- **Automated Anomaly Detection**: Advanced algorithms to detect outliers in sales data
- **Real-time Alerts**: Immediate notifications when anomalies are detected  
- **Interactive Dashboard**: Visual representations of sales data and anomalies
- **Secure Authentication**: JWT-based authentication with role-based access
- **Scalable Architecture**: Microservices design with Docker containerization
- **Data Integration**: API endpoints for integrating with existing sales systems

## Architecture

- **Frontend**: React.js with TypeScript and Tailwind CSS
- **Backend**: FastAPI with Python for REST APIs
- **Database**: PostgreSQL for data storage, Redis for caching
- **Security**: JWT authentication with secure API endpoints
- **Deployment**: Docker containers with Docker Compose orchestration

## Quick Start

### Prerequisites

- Docker and Docker Compose
- Node.js 16+ (for local development)
- Python 3.9+ (for local development)

### Running with Docker

1. Clone the repository
2. Start all services:
   ```bash
   docker-compose up -d
   ```

3. Access the application:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Local Development

#### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

#### Frontend Setup

```bash
cd frontend
npm install
npm start
```

## API Documentation

The API documentation is available at http://localhost:8000/docs when running the backend service.

### Key Endpoints

- `POST /api/v1/auth/login` - User authentication
- `GET /api/v1/sales/` - Retrieve sales data
- `POST /api/v1/sales/` - Add new sales data
- `GET /api/v1/anomalies/` - Get detected anomalies
- `POST /api/v1/anomalies/detect` - Run anomaly detection

## Database Schema

### Sales Data
- `id`: Primary key
- `week_ending`: Date of week ending
- `sales_amount`: Total sales for the week
- `region`: Sales region
- `created_at`: Timestamp

### Anomalies
- `id`: Primary key
- `sales_id`: Foreign key to sales data
- `anomaly_score`: Calculated anomaly score
- `detected_at`: Detection timestamp
- `status`: Alert status

## Security Features

- JWT token-based authentication
- Password hashing with bcrypt
- HTTPS/TLS encryption support
- Input validation and sanitization
- Rate limiting protection

## Monitoring and Logging

- Comprehensive logging for all API requests
- Health check endpoints for monitoring
- Error tracking and alerting
- Performance metrics collection

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is licensed under the MIT License.