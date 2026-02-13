import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from src.main import app
from src.services.db import db

client = TestClient(app)

@pytest.fixture(autouse=True)
def clean_db():
    db._store.clear()
    yield

def test_create_product():
    """Test creating a new product"""
    payload = {
        "name": "Test Product",
        "description": "Unit test item",
        "price": 10.50,
        "stock_quantity": 100
    }
    response = client.post("/products", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test Product"
    assert "id" in data

def test_get_product_cache_miss_then_hit():
    """
    Test the full Cache-Aside flow:
    1. Create Product
    2. Get (Cache Miss) -> Should call DB
    3. Get (Cache Hit) -> Should NOT call DB
    """
    
    create_resp = client.post("/products", json={
        "name": "Cache Test", 
        "price": 50.0, 
        "stock_quantity": 10
    })
    product_id = create_resp.json()["id"]

    with patch("src.services.db.db.get_product", side_effect=db.get_product) as mock_db_get:
        
    
        response1 = client.get(f"/products/{product_id}")
        assert response1.status_code == 200
        assert mock_db_get.call_count == 1  

        response2 = client.get(f"/products/{product_id}")
        assert response2.status_code == 200
        assert mock_db_get.call_count == 1  

def test_update_invalidates_cache():
    """
    Test that updating a product clears the cache.
    """
    
    create_resp = client.post("/products", json={"name": "Update Test", "price": 20.0, "stock_quantity": 5})
    product_id = create_resp.json()["id"]

    client.get(f"/products/{product_id}")

    update_payload = {"price": 25.0}
    response = client.put(f"/products/{product_id}", json=update_payload)
    assert response.status_code == 200
    assert response.json()["price"] == 25.0

    with patch("src.services.db.db.get_product", side_effect=db.get_product) as mock_db_get:
        client.get(f"/products/{product_id}")
        assert mock_db_get.call_count == 1  

def test_delete_invalidates_cache():
    """
    Test that deleting a product clears the cache.
    """
    create_resp = client.post("/products", json={"name": "Delete Test", "price": 10.0, "stock_quantity": 1})
    product_id = create_resp.json()["id"]

    client.get(f"/products/{product_id}")

    delete_resp = client.delete(f"/products/{product_id}")
    assert delete_resp.status_code == 204

    get_resp = client.get(f"/products/{product_id}")
    assert get_resp.status_code == 404