from pydantic import BaseModel, Field, validator
from typing import List
import re

class Product(BaseModel):
    """
    Modelo Pydantic para productos con validaciones integradas
    """
    name: str = Field(
        ..., 
        min_length=1, 
        max_length=100,
        description="Nombre del producto"
    )
    price: float = Field(
        ..., 
        gt=0,
        le=999999.99,
        description="Precio del producto (debe ser mayor a 0)"
    )
    categories: List[str] = Field(
        ..., 
        min_items=1,
        max_items=10,
        description="Lista de categorías del producto"
    )
    
    @validator('name')
    def validate_name(cls, v):
        """Valida que el nombre no contenga caracteres especiales dañinos"""
        if not re.match(r'^[a-zA-Z0-9áéíóúÁÉÍÓÚñÑ\s\-_\.]+$', v):
            raise ValueError('El nombre solo puede contener letras, números, espacios y caracteres básicos')
        return v.strip()
    
    @validator('categories')
    def validate_categories(cls, v):
        """Valida que las categorías no estén vacías y tengan formato válido"""
        if not v:
            raise ValueError('Debe especificar al menos una categoría')
        
        for category in v:
            if not category or not category.strip():
                raise ValueError('Las categorías no pueden estar vacías')
            if len(category.strip()) > 50:
                raise ValueError('Cada categoría debe tener máximo 50 caracteres')
            if not re.match(r'^[a-zA-Z0-9áéíóúÁÉÍÓÚñÑ\s\-_]+$', category.strip()):
                raise ValueError('Las categorías solo pueden contener letras, números y espacios')
        
        # Eliminar duplicados y espacios en blanco
        return list(set([cat.strip() for cat in v if cat.strip()]))
    
    @validator('price')
    def validate_price(cls, v):
        """Valida que el precio tenga máximo 2 decimales"""
        if round(v, 2) != v:
            raise ValueError('El precio debe tener máximo 2 decimales')
        return round(v, 2)

class ProductResponse(BaseModel):
    """
    Modelo de respuesta para productos
    """
    id: int
    name: str
    price: float
    categories: List[str]
    created_at: str
    
    class Config:
        from_attributes = True 