"""
Ejemplo de uso de la API de Productos
Este archivo demuestra cómo interactuar con la API usando requests
"""

import requests
import json
from datetime import datetime

# Configuración
BASE_URL = "http://localhost:8000"
HEADERS = {"Content-Type": "application/json"}

def print_separator(title):
    """Imprime un separador visual"""
    print(f"\n{'='*50}")
    print(f" {title}")
    print(f"{'='*50}")

def print_response(response, operation):
    """Imprime la respuesta de una operación"""
    print(f"\n🔹 {operation}")
    print(f"Status Code: {response.status_code}")
    if response.status_code < 400:
        print("✅ Éxito!")
        print(f"Respuesta: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    else:
        print("❌ Error!")
        print(f"Error: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()

def ejemplo_crear_productos():
    """Ejemplo de creación de productos válidos e inválidos"""
    print_separator("CREANDO PRODUCTOS")
    
    # Producto válido 1
    producto1 = {
        "name": "Smartphone Galaxy S24",
        "price": 899.99,
        "categories": ["Electrónicos", "Móviles", "Tecnología"]
    }
    
    response = requests.post(f"{BASE_URL}/products", json=producto1, headers=HEADERS)
    print_response(response, "Creando smartphone Galaxy S24")
    
    # Producto válido 2
    producto2 = {
        "name": "Auriculares Bluetooth Pro",
        "price": 149.50,
        "categories": ["Audio", "Accesorios"]
    }
    
    response = requests.post(f"{BASE_URL}/products", json=producto2, headers=HEADERS)
    print_response(response, "Creando auriculares Bluetooth")
    
    # Producto válido 3
    producto3 = {
        "name": "Libro de Python Avanzado",
        "price": 45.00,
        "categories": ["Libros", "Programación", "Educación"]
    }
    
    response = requests.post(f"{BASE_URL}/products", json=producto3, headers=HEADERS)
    print_response(response, "Creando libro de Python")

def ejemplo_validaciones():
    """Ejemplo de validaciones de la API"""
    print_separator("PROBANDO VALIDACIONES")
    
    # Nombre inválido (caracteres especiales)
    producto_invalido1 = {
        "name": "Producto@#$%",
        "price": 100.00,
        "categories": ["Test"]
    }
    
    response = requests.post(f"{BASE_URL}/products", json=producto_invalido1, headers=HEADERS)
    print_response(response, "Nombre con caracteres especiales (inválido)")
    
    # Precio inválido (negativo)
    producto_invalido2 = {
        "name": "Producto Test",
        "price": -50.00,
        "categories": ["Test"]
    }
    
    response = requests.post(f"{BASE_URL}/products", json=producto_invalido2, headers=HEADERS)
    print_response(response, "Precio negativo (inválido)")
    
    # Categorías inválidas (lista vacía)
    producto_invalido3 = {
        "name": "Producto Test",
        "price": 100.00,
        "categories": []
    }
    
    response = requests.post(f"{BASE_URL}/products", json=producto_invalido3, headers=HEADERS)
    print_response(response, "Categorías vacías (inválido)")
    
    # Precio con demasiados decimales
    producto_invalido4 = {
        "name": "Producto Test",
        "price": 100.123,
        "categories": ["Test"]
    }
    
    response = requests.post(f"{BASE_URL}/products", json=producto_invalido4, headers=HEADERS)
    print_response(response, "Precio con 3 decimales (inválido)")

def ejemplo_consultas():
    """Ejemplo de consultas a la API"""
    print_separator("CONSULTANDO PRODUCTOS")
    
    # Obtener todos los productos
    response = requests.get(f"{BASE_URL}/products")
    print_response(response, "Obteniendo todos los productos")
    
    # Obtener un producto específico (ID 1)
    response = requests.get(f"{BASE_URL}/products/1")
    print_response(response, "Obteniendo producto con ID 1")
    
    # Intentar obtener un producto que no existe
    response = requests.get(f"{BASE_URL}/products/999")
    print_response(response, "Obteniendo producto inexistente (ID 999)")

def ejemplo_actualizacion():
    """Ejemplo de actualización de productos"""
    print_separator("ACTUALIZANDO PRODUCTOS")
    
    # Actualizar el producto con ID 1
    producto_actualizado = {
        "name": "Smartphone Galaxy S24 Ultra",
        "price": 1099.99,
        "categories": ["Electrónicos", "Móviles", "Tecnología", "Premium"]
    }
    
    response = requests.put(f"{BASE_URL}/products/1", json=producto_actualizado, headers=HEADERS)
    print_response(response, "Actualizando smartphone Galaxy S24 a Ultra")
    
    # Verificar la actualización
    response = requests.get(f"{BASE_URL}/products/1")
    print_response(response, "Verificando producto actualizado")

def ejemplo_eliminacion():
    """Ejemplo de eliminación de productos"""
    print_separator("ELIMINANDO PRODUCTOS")
    
    # Eliminar el producto con ID 3
    response = requests.delete(f"{BASE_URL}/products/3")
    print_response(response, "Eliminando libro de Python")
    
    # Verificar que fue eliminado
    response = requests.get(f"{BASE_URL}/products/3")
    print_response(response, "Verificando que el producto fue eliminado")
    
    # Mostrar productos restantes
    response = requests.get(f"{BASE_URL}/products")
    print_response(response, "Productos restantes después de la eliminación")

def ejemplo_endpoints_sistema():
    """Ejemplo de endpoints del sistema"""
    print_separator("ENDPOINTS DEL SISTEMA")
    
    # Información de la API
    response = requests.get(f"{BASE_URL}/")
    print_response(response, "Información de la API")
    
    # Health check
    response = requests.get(f"{BASE_URL}/health")
    print_response(response, "Estado de salud de la API")

def main():
    """Función principal que ejecuta todos los ejemplos"""
    print("🚀 INICIANDO EJEMPLOS DE USO DE LA API DE PRODUCTOS")
    print(f"📡 Conectando a: {BASE_URL}")
    print(f"⏰ Hora de inicio: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    try:
        # Ejecutar todos los ejemplos
        ejemplo_crear_productos()
        ejemplo_validaciones()
        ejemplo_consultas()
        ejemplo_actualizacion()
        ejemplo_eliminacion()
        ejemplo_endpoints_sistema()
        
        print_separator("EJEMPLOS COMPLETADOS")
        print("✅ Todos los ejemplos se ejecutaron correctamente")
        print("📚 Revisa las respuestas arriba para entender cómo funciona la API")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: No se puede conectar a la API")
        print("💡 Asegúrate de que la API esté ejecutándose con:")
        print("   python main.py")
        print("   o")
        print("   uvicorn main:app --reload --host 0.0.0.0 --port 8000")
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")

if __name__ == "__main__":
    main() 