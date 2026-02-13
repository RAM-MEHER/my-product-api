import time
from typing import Dict, Optional, List
from src.models.product import Product, ProductUpdate

class Database:
    def __init__(self):
        self._store: Dict[str, Product] = {}

    def get_product(self, product_id: str) -> Optional[Product]:
        time.sleep(1) 
        return self._store.get(product_id)

    def create_product(self, product: Product) -> Product:
        self._store[product.id] = product
        return product

    def update_product(self, product_id: str, update_data: ProductUpdate) -> Optional[Product]:
        if product_id not in self._store:
            return None
        
        current_product = self._store[product_id]
        
        updated_data = current_product.model_copy(update=update_data.model_dump(exclude_unset=True))
        
        self._store[product_id] = updated_data
        return updated_data

    def delete_product(self, product_id: str) -> bool:
        if product_id in self._store:
            del self._store[product_id]
            return True
        return False


db = Database()