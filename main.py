from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from models import Product, ProductResponse
from typing import List
import uuid
from datetime import datetime
import json

# Crear instancia de FastAPI
app = FastAPI(
    title="API de Productos",
    description="API para gestionar productos con validaciones integradas",
    version="1.0.0"
)

# Base de datos simulada (en memoria)
products_db = {}
product_counter = 1

@app.get("/", tags=["Información"])
async def root():
    """Endpoint raíz con información de la API"""
    return {
        "message": "API de Productos",
        "version": "1.0.0",
        "endpoints": {
            "POST /products": "Crear un nuevo producto",
            "GET /products": "Obtener todos los productos",
            "GET /products/{product_id}": "Obtener un producto específico",
            "PUT /products/{product_id}": "Actualizar un producto",
            "DELETE /products/{product_id}": "Eliminar un producto"
        }
    }

@app.post("/products", response_model=ProductResponse, status_code=status.HTTP_201_CREATED, tags=["Productos"])
async def create_product(product: Product):
    """
    Crear un nuevo producto con validaciones integradas
    
    - **name**: Nombre del producto (1-100 caracteres)
    - **price**: Precio del producto (mayor a 0, máximo 2 decimales)
    - **categories**: Lista de categorías (1-10 categorías, máximo 50 caracteres cada una)
    """
    global product_counter
    
    try:
        # Crear el producto con ID único
        product_id = product_counter
        product_counter += 1
        
        # Crear entrada en la base de datos
        product_data = {
            "id": product_id,
            "name": product.name,
            "price": product.price,
            "categories": product.categories,
            "created_at": datetime.now().isoformat()
        }
        
        products_db[product_id] = product_data
        
        return ProductResponse(**product_data)
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error interno del servidor: {str(e)}"
        )

@app.get("/products", response_model=List[ProductResponse], tags=["Productos"])
async def get_products():
    """Obtener todos los productos registrados"""
    return [ProductResponse(**product) for product in products_db.values()]

@app.get("/products/{product_id}", response_model=ProductResponse, tags=["Productos"])
async def get_product(product_id: int):
    """Obtener un producto específico por ID"""
    if product_id not in products_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto con ID {product_id} no encontrado"
        )
    
    return ProductResponse(**products_db[product_id])

@app.put("/products/{product_id}", response_model=ProductResponse, tags=["Productos"])
async def update_product(product_id: int, product: Product):
    """Actualizar un producto existente"""
    if product_id not in products_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto con ID {product_id} no encontrado"
        )
    
    try:
        # Actualizar el producto
        product_data = {
            "id": product_id,
            "name": product.name,
            "price": product.price,
            "categories": product.categories,
            "created_at": products_db[product_id]["created_at"]  # Mantener fecha de creación original
        }
        
        products_db[product_id] = product_data
        
        return ProductResponse(**product_data)
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error interno del servidor: {str(e)}"
        )

@app.delete("/products/{product_id}", tags=["Productos"])
async def delete_product(product_id: int):
    """Eliminar un producto"""
    if product_id not in products_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto con ID {product_id} no encontrado"
        )
    
    deleted_product = products_db.pop(product_id)
    
    return {
        "message": f"Producto '{deleted_product['name']}' eliminado exitosamente",
        "deleted_product": ProductResponse(**deleted_product)
    }

@app.get("/health", tags=["Sistema"])
async def health_check():
    """Verificar el estado de la API"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "total_products": len(products_db)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 