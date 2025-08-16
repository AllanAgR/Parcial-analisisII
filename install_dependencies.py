#!/usr/bin/env python3
"""
Script alternativo para instalar dependencias de la API
Este script evita problemas de compilación nativa
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Ejecuta un comando y maneja errores"""
    print(f"🔧 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completado exitosamente")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error en {description}:")
        print(f"   Comando: {command}")
        print(f"   Error: {e.stderr}")
        return False

def install_package(package, description):
    """Instala un paquete individual"""
    command = f"{sys.executable} -m pip install {package}"
    return run_command(command, description)

def main():
    """Función principal de instalación"""
    print("🚀 Instalando dependencias de la API de Productos")
    print("=" * 50)
    
    # Verificar pip
    print("🔍 Verificando pip...")
    try:
        import pip
        print("✅ pip está disponible")
    except ImportError:
        print("❌ pip no está disponible. Instalando...")
        if not run_command(f"{sys.executable} -m ensurepip --upgrade", "Instalando pip"):
            print("❌ No se pudo instalar pip. Por favor, instálalo manualmente.")
            return False
    
    # Actualizar pip
    print("\n📦 Actualizando pip...")
    run_command(f"{sys.executable} -m pip install --upgrade pip", "Actualizando pip")
    
    # Instalar dependencias una por una
    dependencies = [
        ("fastapi", "FastAPI framework"),
        ("uvicorn[standard]", "Servidor ASGI"),
        ("pydantic", "Validación de datos"),
        ("python-multipart", "Manejo de formularios")
    ]
    
    print("\n📥 Instalando dependencias...")
    success_count = 0
    
    for package, description in dependencies:
        if install_package(package, description):
            success_count += 1
        print()
    
    # Verificar instalación
    print("🔍 Verificando instalación...")
    try:
        import fastapi
        import uvicorn
        import pydantic
        print("✅ Todas las dependencias principales están instaladas")
        print(f"📊 {success_count}/{len(dependencies)} paquetes instalados exitosamente")
        
        print("\n🎉 ¡Instalación completada!")
        print("💡 Ahora puedes ejecutar la API con:")
        print("   python main.py")
        
        return True
        
    except ImportError as e:
        print(f"❌ Error al verificar dependencias: {e}")
        print("💡 Intenta instalar manualmente las dependencias faltantes")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 