import asyncio
import random
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.models import SalesData, User
from app.core.security import get_password_hash


async def create_sample_data():
    """
    Create sample sales data for testing the anomaly detection system.
    """
    db = SessionLocal()
    
    try:
        # Create sample users if they don't exist
        existing_users = db.query(User).count()
        if existing_users == 0:
            # Create admin user
            admin_user = User(
                email="admin@example.com",
                hashed_password=get_password_hash("admin123"),
                full_name="System Administrator",
                is_active=True,
                is_superuser=True,
            )
            db.add(admin_user)
            
            # Create regular user
            user = User(
                email="user@example.com",
                hashed_password=get_password_hash("user123"),
                full_name="Regular User",
                is_active=True,
                is_superuser=False,
            )
            db.add(user)
            db.commit()
            print("Created sample users")
        
        # Check if sales data already exists
        existing_sales = db.query(SalesData).count()
        if existing_sales > 0:
            print(f"Sales data already exists ({existing_sales} records). Skipping sample data creation.")
            return
        
        # Define regions and product categories
        regions = ["North", "South", "East", "West", "Central"]
        categories = ["Electronics", "Clothing", "Home", "Sports", "Books"]
        
        # Generate 20 weeks of data (approximately 5 months)
        start_date = datetime.now() - timedelta(weeks=20)
        sample_data = []
        
        for week in range(20):
            week_ending = start_date + timedelta(weeks=week)
            
            for region in regions:
                # Base sales amount with some variation
                base_amount = random.uniform(50000, 100000)
                
                # Add seasonal trends
                seasonal_factor = 1 + 0.2 * random.sin(week * 0.3)
                
                # Add regional differences
                regional_factors = {
                    "North": 1.2,
                    "South": 0.9,
                    "East": 1.1,
                    "West": 1.0,
                    "Central": 0.8
                }
                
                sales_amount = base_amount * seasonal_factor * regional_factors[region]
                
                # Add some anomalies (10% chance)
                if random.random() < 0.1:
                    # Create an anomaly
                    if random.random() < 0.5:
                        # High anomaly (spike)
                        sales_amount *= random.uniform(2.0, 3.0)
                    else:
                        # Low anomaly (dip)
                        sales_amount *= random.uniform(0.2, 0.5)
                
                # Add normal noise
                sales_amount *= random.uniform(0.9, 1.1)
                
                sales_data = SalesData(
                    week_ending=week_ending,
                    sales_amount=round(sales_amount, 2),
                    region=region,
                    product_category=random.choice(categories)
                )
                sample_data.append(sales_data)
        
        # Add all sample data to database
        db.add_all(sample_data)
        db.commit()
        
        print(f"Created {len(sample_data)} sample sales records")
        
        # Print some statistics
        total_sales = sum(item.sales_amount for item in sample_data)
        avg_sales = total_sales / len(sample_data)
        
        print(f"Total sales: ${total_sales:,.2f}")
        print(f"Average weekly sales: ${avg_sales:,.2f}")
        print(f"Date range: {start_date.date()} to {(start_date + timedelta(weeks=19)).date()}")
        
        # Show sales by region
        region_totals = {}
        for item in sample_data:
            region_totals[item.region] = region_totals.get(item.region, 0) + item.sales_amount
        
        print("\nSales by region:")
        for region, total in sorted(region_totals.items()):
            print(f"  {region}: ${total:,.2f}")
    
    except Exception as e:
        print(f"Error creating sample data: {e}")
        db.rollback()
    
    finally:
        db.close()


if __name__ == "__main__":
    asyncio.run(create_sample_data())