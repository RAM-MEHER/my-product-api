# High-Performance Product API 🚀

A robust, Dockerized RESTful API for managing a product catalog. This project demonstrates high-performance backend engineering using **FastAPI** for the service layer and **Redis** for distributed caching, implementing the **Cache-Aside** pattern to ensure data consistency and low latency.

## 📋 Features

* **High Performance:** Utilizes Redis to cache frequently accessed data, significantly reducing database load.
* **Cache Consistency:** Implements "Cache-Aside" strategy with automatic invalidation on updates (PUT) and deletes (DELETE).
* **Resilience:** Graceful degradation; if Redis goes down, the API continues to function by falling back to the database.
* **Dockerized:** Fully containerized setup with Docker Compose for one-command execution.
* **Type Safety:** Built with Python 3.9+ and Pydantic for rigorous data validation.

## 🛠️ Tech Stack

* **Language:** Python 3.9
* **Framework:** FastAPI
* **Caching:** Redis (6-alpine)
* **Containerization:** Docker & Docker Compose
* **Testing:** Pytest & Httpx

## ⚙️ Architecture & Design Decisions

### Caching Strategy: Cache-Aside
I chose the **Cache-Aside (Lazy Loading)** pattern for this application.
1.  **Read (GET):** The application first queries Redis.
    * *Hit:* Returns cached data immediately (Fast).
    * *Miss:* Queries the database, returns the result, and stores it in Redis for future requests.
2.  **Write (POST/PUT/DELETE):** The application writes to the Database first.
    * Upon success, the related cache key is **Invalidated** (deleted).
    * This forces the next read to fetch fresh data from the DB, preventing stale data issues.

### Resilience
The caching layer is wrapped in `try-except` blocks. If the Redis service is unreachable, the application logs the error but does not crash. It seamlessly falls back to the primary database, ensuring high availability.

## 🚀 Getting Started

### Prerequisites
* Docker
* Docker Compose

### Installation & Running

1.  **Clone the repository:**
    ```bash
    git clone <https://github.com/RAM-MEHER/my-product-api>
    cd my-product-api
    ```

2.  **Start the application:**
    ```bash
    docker-compose up --build
    ```
    *The API will be available at `http://localhost:8080`.*

3.  **Explore the API:**
    Open your browser to the interactive documentation:
    👉 **http://localhost:8080/docs**

## 📂 Project Structure
```text
my-product-api/
├── src/
│   ├── api/routes.py       # API Endpoints & Logic
│   ├── models/product.py   # Pydantic Data Models
│   ├── services/           # Business Logic
│   │   ├── cache.py        # Redis Integration
│   │   └── db.py           # Simulated Database
│   ├── config.py           # Environment Configuration
│   └── main.py             # Application Entry Point
├── tests/                  # Automated Tests
├── Dockerfile              # Multi-stage Docker build
├── docker-compose.yml      # Container Orchestration
└── requirements.txt        # Python Dependencies
```

## 🌱 Database Seeding

To facilitate manual testing and demonstration, the application includes an automatic seeding mechanism. On startup, if the database is found to be empty, the system will automatically inject **3 sample products**:

1.  **Gaming Laptop** ($1500.00)
2.  **Wireless Mouse** ($25.50)
3.  **Mechanical Keyboard** ($85.00)

This allows you to test `GET /products/{id}` endpoints immediately after `docker-compose up` without needing to manually create data first.

## 🧪 Running Tests

This project includes a comprehensive test suite using `pytest`. The tests run inside the Docker container to ensure full connectivity with the Redis service.

**Run the automated tests:**
```bash
docker-compose exec api-service pytest tests/ -v
```
### Test Scenarios Covered:

**✅ test_create_product :** Verifies successful object creation.

**✅ test_get_product_cache_miss_then_hit :** Proves that the first request hits the DB and the second hits the Cache.

**✅ test_update_invalidates_cache :** Ensures updating a product clears the old cache entry.

**✅ test_delete_invalidates_cache :** Ensures deleting a product removes it from the cache.