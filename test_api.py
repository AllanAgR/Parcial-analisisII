import requests
import json

# URL base de la API
BASE_URL = "http://localhost:8000"

def test_create_product():
    """Prueba crear un producto válido"""
    print("=== Probando creación de producto válido ===")
    
    product_data = {
        "name": "Laptop Gaming Pro",
        "price": 1299.99,
        "categories": ["Electrónicos", "Computadoras", "Gaming"]
    }
    
    response = requests.post(f"{BASE_URL}/products", json=product_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()

def test_invalid_product_name():
    """Prueba crear un producto con nombre inválido"""
    print("=== Probando nombre de producto inválido ===")
    
    product_data = {
        "name": "Laptop@#$%",  # Caracteres especiales no permitidos
        "price": 1299.99,
        "categories": ["Electrónicos"]
    }
    
    response = requests.post(f"{BASE_URL}/products", json=product_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()

def test_invalid_price():
    """Prueba crear un producto con precio inválido"""
    print("=== Probando precio inválido ===")
    
    product_data = {
        "name": "Laptop Gaming Pro",
        "price": -100,  # Precio negativo no permitido
        "categories": ["Electrónicos"]
    }
    
    response = requests.post(f"{BASE_URL}/products", json=product_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()

def test_invalid_categories():
    """Prueba crear un producto con categorías inválidas"""
    print("=== Probando categorías inválidas ===")
    
    product_data = {
        "name": "Laptop Gaming Pro",
        "price": 1299.99,
        "categories": []  # Lista vacía no permitida
    }
    
    response = requests.post(f"{BASE_URL}/products", json=product_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()

def test_get_products():
    """Prueba obtener todos los productos"""
    print("=== Probando obtener todos los productos ===")
    
    response = requests.get(f"{BASE_URL}/products")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()

def test_health_check():
    """Prueba el endpoint de salud"""
    print("=== Probando health check ===")
    
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()

if __name__ == "__main__":
    print("🚀 Iniciando pruebas de la API de Productos\n")
    
    try:
        # Probar endpoint de salud
        test_health_check()
        
        # Probar creación de productos
        test_create_product()
        test_invalid_product_name()
        test_invalid_price()
        test_invalid_categories()
        
        # Probar obtención de productos
        test_get_products()
        
        print("✅ Todas las pruebas completadas")
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se puede conectar a la API. Asegúrate de que esté ejecutándose en http://localhost:8000")
    except Exception as e:
        print(f"❌ Error durante las pruebas: {e}") 