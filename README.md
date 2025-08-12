# Anomaly Detection System

A comprehensive system for detecting anomalies in weekly sales data with real-time alerts and data visualization, built according to enterprise architecture best practices.

## 📋 Features

### Core Functionality
- **Automated Anomaly Detection**: Advanced statistical algorithms (Z-score, seasonal, trend analysis)
- **Real-time Alerts**: Immediate notifications when anomalies are detected  
- **Interactive Dashboard**: Visual representations of sales data and anomalies with charts and graphs
- **Sales Data Management**: Complete CRUD operations for sales data with filtering and search
- **Multi-Region Support**: Track sales across different geographic regions
- **Anomaly Management**: Acknowledge and resolve detected anomalies with workflow tracking

### Security & Authentication
- **JWT-based Authentication**: Secure token-based authentication system
- **Role-based Access Control**: Admin and user roles with appropriate permissions
- **Password Security**: Bcrypt hashing for secure password storage
- **HTTPS Support**: Full SSL/TLS encryption support

### Technical Excellence
- **Microservices Architecture**: Scalable, maintainable service-oriented design
- **Database Design**: PostgreSQL with Redis caching for optimal performance
- **API Documentation**: Auto-generated OpenAPI/Swagger documentation
- **Comprehensive Testing**: Unit tests, integration tests, and API tests
- **Docker Containerization**: Easy deployment with Docker Compose
- **Responsive Design**: Mobile-friendly interface with accessibility features

## 🏗️ Architecture

### Technology Stack
- **Frontend**: React.js with TypeScript, Tailwind CSS for styling
- **Backend**: FastAPI (Python) with SQLAlchemy ORM
- **Database**: PostgreSQL for data storage, Redis for caching
- **Authentication**: JWT tokens with OAuth 2.0 compatibility
- **Deployment**: Docker containers with Docker Compose orchestration
- **Testing**: Pytest for backend, Jest for frontend

### System Components
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   React.js      │    │   FastAPI       │    │  PostgreSQL     │
│   Frontend      │◄──►│   Backend       │◄──►│  Database       │
│   (Port 3000)   │    │   (Port 8000)   │    │  (Port 5432)    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       ▼                       │
         │              ┌─────────────────┐              │
         │              │     Redis       │              │
         └──────────────┤     Cache       │──────────────┘
                        │   (Port 6379)   │
                        └─────────────────┘
```

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- 4GB+ available RAM
- Ports 3000, 8000, 5432, 6379 available

### One-Command Setup
```bash
git clone <repository-url>
cd Myapp05
chmod +x setup.sh
./setup.sh
```

### Manual Setup
```bash
# 1. Environment setup
cp .env.example .env

# 2. Start infrastructure
docker compose up -d postgres redis

# 3. Start backend
docker compose up -d backend

# 4. Create sample data (optional)
docker compose exec backend python create_sample_data.py

# 5. Start frontend
docker compose up -d frontend
```

### Access the Application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

### Default Credentials
- **Email**: `admin@example.com`
- **Password**: `admin123`

## 📊 Anomaly Detection Algorithms

### Statistical Methods Implemented

#### 1. Z-Score Analysis
- Identifies outliers based on standard deviations from the mean
- Configurable threshold (default: 2.0 standard deviations)
- Effective for detecting sudden spikes or drops in sales

#### 2. Seasonal Pattern Analysis
- Uses moving averages to detect seasonal anomalies
- 4-week moving average for monthly seasonality detection
- Identifies when current sales deviate significantly from expected seasonal patterns

#### 3. Trend Analysis
- Monitors week-over-week percentage changes
- Detects unusual acceleration or deceleration in sales trends
- Identifies both positive and negative trend anomalies

### Anomaly Types
- **High**: Sales significantly above normal levels
- **Low**: Sales significantly below normal levels
- **Pattern**: Deviations from expected seasonal patterns
- **Trend High**: Unusual upward trend changes
- **Trend Low**: Unusual downward trend changes

## 🔧 Development

### Backend Development
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend Development
```bash
cd frontend
npm install
npm start
```

### Running Tests
```bash
# Backend tests
cd backend && pytest tests/ -v

# Frontend tests  
cd frontend && npm test
```

## 📋 API Documentation

### Key Endpoints

#### Authentication
- `POST /api/v1/auth/login` - User authentication
- `POST /api/v1/auth/register` - User registration

#### Sales Data
- `GET /api/v1/sales/` - Retrieve sales data with filtering
- `POST /api/v1/sales/` - Add new sales data
- `GET /api/v1/sales/regions/` - Get available regions

#### Anomaly Detection
- `GET /api/v1/anomalies/` - Get detected anomalies
- `POST /api/v1/anomalies/detect` - Run anomaly detection
- `PUT /api/v1/anomalies/{id}/acknowledge` - Acknowledge anomaly
- `PUT /api/v1/anomalies/{id}/resolve` - Resolve anomaly
- `GET /api/v1/anomalies/stats/summary` - Get anomaly statistics

### API Features
- **Pagination**: Built-in pagination for large datasets
- **Filtering**: Advanced filtering capabilities
- **Validation**: Comprehensive input validation
- **Error Handling**: Detailed error responses
- **Rate Limiting**: Protection against abuse

## 🗄️ Database Schema

### Core Tables

#### Users
- User authentication and profile information
- Role-based access control
- Password security with bcrypt hashing

#### Sales Data
- Weekly sales records by region
- Product category tracking
- Timestamp tracking for audit purposes

#### Anomalies
- Detected anomaly records
- Confidence scores and descriptions
- Status tracking (active, acknowledged, resolved)
- Links to associated sales data

## 🔒 Security Features

### Authentication & Authorization
- JWT token-based authentication
- Secure password hashing with bcrypt
- Session management with token expiration
- Role-based access control

### Data Protection
- HTTPS/TLS encryption for data in transit
- Database encryption for data at rest
- Input validation and sanitization
- SQL injection prevention
- CORS protection

### Security Best Practices
- Environment variable configuration
- Secret key management
- Rate limiting protection
- Audit logging

## 🚀 Deployment

### Production Deployment
See [DEPLOYMENT.md](./DEPLOYMENT.md) for detailed deployment instructions including:
- Production environment setup
- Security configurations
- Scaling considerations
- Monitoring and maintenance

### Environment Configuration
```bash
# Required environment variables
DATABASE_URL=postgresql://user:pass@host:port/db
REDIS_URL=redis://host:port/db
SECRET_KEY=your-32-character-secret-key
BACKEND_CORS_ORIGINS=https://yourdomain.com
```

## 📖 Documentation

- **[User Guide](./USER_GUIDE.md)**: Complete user documentation
- **[Deployment Guide](./DEPLOYMENT.md)**: Deployment and operations
- **[API Documentation](http://localhost:8000/docs)**: Interactive API docs (when running)

## 🧪 Testing Strategy

### Backend Testing
- Unit tests for business logic
- Integration tests for API endpoints
- Database operation tests
- Anomaly detection algorithm tests

### Frontend Testing
- Component unit tests
- Integration tests for user flows
- Accessibility testing
- Responsive design testing

## 📈 Performance & Scalability

### Optimization Features
- Database indexing for query performance
- Redis caching for frequently accessed data
- Efficient SQL queries with pagination
- Lazy loading for large datasets
- API response caching

### Scaling Capabilities
- Horizontal scaling with load balancers
- Database connection pooling
- Microservices architecture for independent scaling
- CDN support for static assets

## 🤝 Contributing

### Development Workflow
1. Fork the repository
2. Create a feature branch
3. Make your changes with tests
4. Ensure all tests pass
5. Submit a pull request

### Code Standards
- Python: PEP 8 compliance
- TypeScript: ESLint configuration
- Database: Migration-based schema changes
- Documentation: Comprehensive inline documentation

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

### Getting Help
1. Check the [User Guide](./USER_GUIDE.md) for usage instructions
2. Review [API Documentation](http://localhost:8000/docs) for integration
3. Check the [Deployment Guide](./DEPLOYMENT.md) for setup issues
4. Open an issue for bugs or feature requests

### Troubleshooting
Common issues and solutions are documented in the [Deployment Guide](./DEPLOYMENT.md#troubleshooting).

---

**Built with ❤️ using modern web technologies and enterprise architecture best practices.**