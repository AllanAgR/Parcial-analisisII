# API de Productos con FastAPI

Una API REST completa para gestionar productos con validaciones integradas usando FastAPI y Pydantic.

## 🚀 Características

- **FastAPI**: Framework moderno y rápido para APIs en Python
- **Pydantic**: Validación automática de datos con modelos
- **Validaciones integradas**: Prevención de datos inconsistentes
- **Documentación automática**: Swagger UI incluida
- **CRUD completo**: Crear, leer, actualizar y eliminar productos

## 📋 Requisitos

- Python 3.8+
- pip (gestor de paquetes de Python)

## 🛠️ Instalación

1. **Clonar o descargar el proyecto**
2. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Ejecución

### Iniciar la API:
```bash
python main.py
```

O alternativamente:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Acceder a la documentación:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📚 Endpoints Disponibles

### Productos
- `POST /products` - Crear un nuevo producto
- `GET /products` - Obtener todos los productos
- `GET /products/{id}` - Obtener un producto específico
- `PUT /products/{id}` - Actualizar un producto
- `DELETE /products/{id}` - Eliminar un producto

### Sistema
- `GET /` - Información de la API
- `GET /health` - Estado de salud de la API

## 🔍 Validaciones Implementadas

### Nombre del Producto
- Longitud: 1-100 caracteres
- Caracteres permitidos: letras, números, espacios, guiones, puntos y guiones bajos
- No se permiten caracteres especiales dañinos

### Precio
- Debe ser mayor a 0
- Máximo 2 decimales
- Límite superior: 999,999.99

### Categorías
- Mínimo 1 categoría, máximo 10
- Cada categoría: máximo 50 caracteres
- Solo letras, números y espacios
- Se eliminan duplicados automáticamente
- Se eliminan espacios en blanco

## 📝 Ejemplo de Uso

### Crear un producto válido:
```bash
curl -X POST "http://localhost:8000/products" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Laptop Gaming Pro",
       "price": 1299.99,
       "categories": ["Electrónicos", "Computadoras", "Gaming"]
     }'
```

### Respuesta exitosa:
```json
{
  "id": 1,
  "name": "Laptop Gaming Pro",
  "price": 1299.99,
  "categories": ["Electrónicos", "Computadoras", "Gaming"],
  "created_at": "2024-01-15T10:30:00.123456"
}
```

## 🧪 Pruebas

Ejecutar el archivo de pruebas:
```bash
python test_api.py
```

**Nota**: Asegúrate de que la API esté ejecutándose antes de correr las pruebas.

## 📊 Estructura del Proyecto

```
├── main.py              # API principal con FastAPI
├── models.py            # Modelos Pydantic y validaciones
├── test_api.py          # Script de pruebas
├── requirements.txt     # Dependencias del proyecto
└── README.md           # Este archivo
```

## 🔧 Personalización

### Agregar nuevas validaciones:
Edita el archivo `models.py` y agrega nuevos validadores usando el decorador `@validator`.

### Modificar límites:
Cambia los valores en los campos `Field()` de los modelos Pydantic.

### Agregar nuevos campos:
Extiende la clase `Product` en `models.py` y actualiza los endpoints correspondientes.

## 🚨 Manejo de Errores

La API incluye manejo de errores para:
- Datos de entrada inválidos (400 Bad Request)
- Productos no encontrados (404 Not Found)
- Errores internos del servidor (500 Internal Server Error)

## 📈 Próximas Mejoras

- [ ] Base de datos persistente (PostgreSQL/SQLite)
- [ ] Autenticación y autorización
- [ ] Paginación para listas grandes
- [ ] Búsqueda y filtros
- [ ] Logs estructurados
- [ ] Tests unitarios con pytest
- [ ] Docker containerization

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature
3. Commit tus cambios
4. Push a la rama
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

---

**Desarrollado con ❤️ usando FastAPI y Pydantic** 