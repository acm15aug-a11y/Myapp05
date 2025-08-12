#!/bin/bash
set -e

echo "🚀 Setting up Anomaly Detection System..."

# Create environment file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating environment configuration..."
    cp .env.example .env
    echo "✅ Environment file created. Please review .env and update as needed."
fi

# Start services with Docker Compose
echo "🐳 Starting services with Docker Compose..."
docker compose up -d postgres redis

# Wait for database to be ready
echo "⏳ Waiting for database to be ready..."
sleep 10

# Build and start backend
echo "🔧 Building and starting backend..."
docker compose up -d backend

# Wait for backend to be ready
echo "⏳ Waiting for backend to be ready..."
sleep 15

# Create sample data
echo "📊 Creating sample data..."
docker compose exec backend python create_sample_data.py

# Build and start frontend
echo "🎨 Building and starting frontend..."
docker compose up -d frontend

echo "✅ Setup complete!"
echo ""
echo "🌐 Access the application:"
echo "   Frontend: http://localhost:3000"
echo "   Backend API: http://localhost:8000"
echo "   API Documentation: http://localhost:8000/docs"
echo ""
echo "👤 Default login credentials:"
echo "   Email: admin@example.com"
echo "   Password: admin123"
echo ""
echo "🔧 Useful commands:"
echo "   View logs: docker compose logs -f"
echo "   Stop services: docker compose down"
echo "   Restart services: docker compose restart"