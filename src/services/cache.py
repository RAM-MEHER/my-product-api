import json
import redis
from typing import Optional, Any
from src.config import settings

class CacheService:
    def __init__(self):
   
        self.client = redis.Redis(
            host=settings.REDIS_HOST,
            port=settings.REDIS_PORT,
            decode_responses=True,
            socket_connect_timeout=2  
        )
        self.ttl = settings.CACHE_TTL_SECONDS

    def get_product(self, product_id: str) -> Optional[dict]:
        """
        Retrieve a product from cache.
        Returns the product dictionary if found, None if not found or if Redis is down.
        """
        try:
           
            key = f"product:{product_id}"
            data = self.client.get(key)
            
            if data:
                print(f"🔥 CACHE HIT: {product_id}")  # Log for demonstration
                return json.loads(data)
            
            print(f"❄️ CACHE MISS: {product_id}")
            return None
            
        except redis.RedisError as e:
           
            print(f"⚠️ REDIS ERROR (GET): {e}")
            return None

    def set_product(self, product_id: str, product_data: dict):
        """
        Save a product to cache with a Time-To-Live (TTL).
        """
        try:
            key = f"product:{product_id}"
            json_data = json.dumps(product_data)
            
            self.client.setex(key, self.ttl, json_data)
            print(f"💾 CACHED: {product_id}")
            
        except redis.RedisError as e:
            print(f"⚠️ REDIS ERROR (SET): {e}")

    def invalidate_product(self, product_id: str):
        """
        Remove a product from cache (used after Update/Delete).
        """
        try:
            key = f"product:{product_id}"
            self.client.delete(key)
            print(f"🗑️ INVALIDATED: {product_id}")
            
        except redis.RedisError as e:
            print(f"⚠️ REDIS ERROR (DELETE): {e}")

    def ping(self) -> bool:
        """Health check helper"""
        try:
            return self.client.ping()
        except redis.RedisError:
            return False

cache = CacheService()