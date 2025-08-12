# Deployment Guide

## Quick Start with Docker Compose

### Prerequisites
- Docker and Docker Compose installed
- At least 4GB of available RAM
- Ports 3000, 8000, 5432, and 6379 available

### 1. Automated Setup
```bash
# Clone the repository
git clone <repository-url>
cd Myapp05

# Run the automated setup script
./setup.sh
```

### 2. Manual Setup

#### Step 1: Environment Configuration
```bash
# Copy environment template
cp .env.example .env

# Edit environment variables as needed
nano .env
```

#### Step 2: Start Infrastructure Services
```bash
# Start PostgreSQL and Redis
docker compose up -d postgres redis

# Wait for services to be ready
sleep 10
```

#### Step 3: Start Backend
```bash
# Build and start backend service
docker compose up -d backend

# Wait for backend to initialize
sleep 15

# Check backend health
curl http://localhost:8000/health
```

#### Step 4: Create Sample Data (Optional)
```bash
# Generate sample sales data for testing
docker compose exec backend python create_sample_data.py
```

#### Step 5: Start Frontend
```bash
# Build and start frontend service
docker compose up -d frontend

# Wait for frontend to build and start
sleep 30
```

### 3. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **PostgreSQL**: localhost:5432 (postgres/postgres)
- **Redis**: localhost:6379

### 4. Default Credentials

**Admin User:**
- Email: `admin@example.com`
- Password: `admin123`

## Production Deployment

### Environment Variables

Create a production `.env` file with secure values:

```bash
# Database (use a managed database service in production)
DATABASE_URL=postgresql://user:password@db-host:5432/anomaly_detection

# Redis (use a managed Redis service in production)
REDIS_URL=redis://redis-host:6379/0

# Security (MUST be changed in production)
SECRET_KEY=your-super-secure-32-character-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# API Configuration
API_V1_STR=/api/v1
PROJECT_NAME=Anomaly Detection API

# CORS Origins (update with your domain)
BACKEND_CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com

# Anomaly Detection Settings
ANOMALY_THRESHOLD=2.0
MIN_DATA_POINTS=4
```

### Security Considerations

1. **Change default credentials** immediately
2. **Use HTTPS** in production
3. **Secure the database** with proper authentication
4. **Use environment variables** for all secrets
5. **Regular backups** of the PostgreSQL database
6. **Monitor application logs** for security issues

### Scaling Considerations

1. **Database**: Use a managed PostgreSQL service (AWS RDS, Google Cloud SQL)
2. **Cache**: Use a managed Redis service (AWS ElastiCache, Redis Cloud)
3. **Backend**: Scale horizontally using multiple backend instances behind a load balancer
4. **Frontend**: Use a CDN for static asset delivery
5. **Monitoring**: Implement comprehensive logging and monitoring

## Development Setup

### Backend Development
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export DATABASE_URL="sqlite:///./anomaly_detection.db"
export SECRET_KEY="dev-secret-key"

# Run development server
uvicorn app.main:app --reload --port 8000
```

### Frontend Development
```bash
cd frontend

# Install dependencies
npm install

# Set environment variables
export REACT_APP_API_URL=http://localhost:8000

# Start development server
npm start
```

### Running Tests

#### Backend Tests
```bash
cd backend
pytest tests/ -v
```

#### Frontend Tests
```bash
cd frontend
npm test
```

## Troubleshooting

### Common Issues

1. **Port conflicts**: Ensure ports 3000, 8000, 5432, 6379 are available
2. **Database connection**: Check PostgreSQL is running and accessible
3. **Memory issues**: Ensure at least 4GB RAM available
4. **Permission errors**: Check Docker permissions

### Useful Commands

```bash
# View all service logs
docker compose logs -f

# View specific service logs
docker compose logs -f backend
docker compose logs -f frontend

# Restart all services
docker compose restart

# Stop all services
docker compose down

# Remove all containers and volumes
docker compose down -v

# Rebuild containers
docker compose build --no-cache

# Access backend container shell
docker compose exec backend bash

# Access database
docker compose exec postgres psql -U postgres -d anomaly_detection
```

### Health Checks

```bash
# Backend health
curl http://localhost:8000/health

# Frontend health
curl http://localhost:3000

# Database health
docker compose exec postgres pg_isready -U postgres

# Redis health
docker compose exec redis redis-cli ping
```

## Monitoring and Maintenance

### Log Monitoring
- Backend logs: Available via `docker compose logs backend`
- Frontend logs: Available via `docker compose logs frontend`
- Database logs: Available via `docker compose logs postgres`

### Performance Monitoring
- API response times: Monitor via `/docs` endpoint
- Database performance: Monitor connection counts and query times
- Memory usage: Monitor container resource usage

### Backup Strategy
```bash
# Backup database
docker compose exec postgres pg_dump -U postgres anomaly_detection > backup.sql

# Restore database
docker compose exec -T postgres psql -U postgres anomaly_detection < backup.sql
```

### Updates and Maintenance
1. Regular security updates for base images
2. Monitor for dependency vulnerabilities
3. Regular database maintenance and optimization
4. Monitor disk space and cleanup old logs
5. Regular testing of backup and restore procedures