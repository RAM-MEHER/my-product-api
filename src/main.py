from fastapi import FastAPI
from src.api.routes import router
from src.services.cache import cache
from src.services.db import db
from src.models.product import Product

app = FastAPI(
    title="High-Performance Product API",
    description="A Redis-cached API for product management",
    version="1.0.0"
)

app.include_router(router)

def seed_database():
    """Populate the DB with sample data if empty."""
    
    if not db._store:
        sample_products = [
            Product(name="Gaming Laptop", description="High-performance rig", price=1500.00, stock_quantity=10),
            Product(name="Wireless Mouse", description="Ergonomic design", price=25.50, stock_quantity=50),
            Product(name="Mechanical Keyboard", description="Clicky switches", price=85.00, stock_quantity=20)
        ]
        for p in sample_products:
            db.create_product(p)
        print(f"🌱 Database seeded with {len(sample_products)} products.")

@app.on_event("startup")
async def startup_event():
    """
    Verify Redis connection and seed DB on startup.
    """

    if cache.ping():
        print("✅ Connected to Redis successfully!")
    else:
        print("⚠️ WARNING: Could not connect to Redis. Caching will be disabled.")
    
    
    seed_database()

@app.get("/health")
def health_check():
    """
    Simple health check for Docker.
    """
    redis_status = "up" if cache.ping() else "down"
    return {"status": "ok", "redis": redis_status}