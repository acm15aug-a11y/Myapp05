import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.core.database import get_db, Base
from app.models.models import User, SalesData
from app.core.security import get_password_hash

# Create test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Override dependency
def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

# Create tables
Base.metadata.create_all(bind=engine)

client = TestClient(app)


@pytest.fixture
def test_user():
    db = TestingSessionLocal()
    user = User(
        email="test@example.com",
        hashed_password=get_password_hash("testpass123"),
        full_name="Test User",
        is_active=True,
        is_superuser=False,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    db.close()
    return user


@pytest.fixture
def admin_user():
    db = TestingSessionLocal()
    user = User(
        email="admin@test.com",
        hashed_password=get_password_hash("adminpass123"),
        full_name="Admin User",
        is_active=True,
        is_superuser=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    db.close()
    return user


@pytest.fixture
def auth_token(test_user):
    response = client.post(
        "/api/v1/auth/login",
        data={"username": "test@example.com", "password": "testpass123"}
    )
    return response.json()["access_token"]


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Anomaly Detection API"


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_register_user():
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "newuser@example.com",
            "password": "newpass123",
            "full_name": "New User"
        }
    )
    assert response.status_code == 200
    assert response.json()["email"] == "newuser@example.com"


def test_login_user(test_user):
    response = client.post(
        "/api/v1/auth/login",
        data={"username": "test@example.com", "password": "testpass123"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_invalid_credentials():
    response = client.post(
        "/api/v1/auth/login",
        data={"username": "wrong@example.com", "password": "wrongpass"}
    )
    assert response.status_code == 401


def test_get_current_user(auth_token):
    response = client.get(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == 200
    assert response.json()["email"] == "test@example.com"


def test_create_sales_data(auth_token):
    response = client.post(
        "/api/v1/sales/",
        json={
            "week_ending": "2023-12-31T00:00:00",
            "sales_amount": 50000.0,
            "region": "North",
            "product_category": "Electronics"
        },
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == 200
    assert response.json()["sales_amount"] == 50000.0
    assert response.json()["region"] == "North"


def test_get_sales_data(auth_token):
    # First create some sales data
    client.post(
        "/api/v1/sales/",
        json={
            "week_ending": "2023-12-31T00:00:00",
            "sales_amount": 60000.0,
            "region": "South",
            "product_category": "Clothing"
        },
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    
    response = client.get(
        "/api/v1/sales/",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_detect_anomalies(auth_token):
    # First create some sales data
    sales_data = [
        {"week_ending": "2023-12-01T00:00:00", "sales_amount": 50000.0, "region": "Test"},
        {"week_ending": "2023-12-08T00:00:00", "sales_amount": 52000.0, "region": "Test"},
        {"week_ending": "2023-12-15T00:00:00", "sales_amount": 51000.0, "region": "Test"},
        {"week_ending": "2023-12-22T00:00:00", "sales_amount": 100000.0, "region": "Test"},  # Anomaly
        {"week_ending": "2023-12-29T00:00:00", "sales_amount": 49000.0, "region": "Test"},
    ]
    
    for data in sales_data:
        client.post(
            "/api/v1/sales/",
            json=data,
            headers={"Authorization": f"Bearer {auth_token}"}
        )
    
    response = client.post(
        "/api/v1/anomalies/detect",
        json={"region": "Test"},
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == 200
    assert response.json()["total_records_analyzed"] >= 0


def test_get_anomalies(auth_token):
    response = client.get(
        "/api/v1/anomalies/",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_unauthorized_access():
    response = client.get("/api/v1/users/me")
    assert response.status_code == 401


def test_get_regions(auth_token):
    response = client.get(
        "/api/v1/sales/regions/",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_anomaly_stats(auth_token):
    response = client.get(
        "/api/v1/anomalies/stats/summary",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == 200
    stats = response.json()
    assert "total_anomalies" in stats
    assert "active_anomalies" in stats


# Cleanup
def teardown_module():
    import os
    try:
        os.remove("test.db")
    except FileNotFoundError:
        pass