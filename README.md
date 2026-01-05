# Inventory Manager 
Este es un proyecto **junior en Python** que simula un **gestor de inventario básico** desde la consola . Permite **agregar, ver, buscar, modificar y eliminar productos**, con persistencia de datos usando un archivo JSON. Este proyecto está diseñado para demostrar **manejo de listas, diccionarios, control de flujo, funciones y persistencia de datos**.
 
## Funcionalidades
1. **Agregar producto**: Ingresa nombre, cantidad y precio. Valida entradas para evitar errores.  
2. **Ver inventario**: Muestra todos los productos con su cantidad y precio.  
3. **Buscar producto**: Busca por nombre (no distingue mayúsculas/minúsculas).  
4. **Modificar cantidad**: Cambia la cantidad de un producto existente.  
5. **Eliminar producto**: Elimina un producto del inventario.  
6. **Persistencia de datos**: Todos los productos se guardan automáticamente en `inventory.json`. Al iniciar el programa, se cargan los productos previamente guardados.
 
## Tecnologías y habilidades demostradas
- Python 3  
- Listas y diccionarios  
- Funciones y modularidad del código  
- Control de flujo (`if`, `while`, `for`)  
- Manejo básico de errores (`try/except`)  
- Persistencia de datos con JSON  
- Uso de Git y GitHub  
 
## Cómo ejecutar el proyecto
- Clonar el repositorio: `git clone https://github.com/apgtest/inventory_manager_python.git`  
- Ir a la carpeta del proyecto: `cd inventory_manager_python`  
- Ejecutar el programa: `python main.py`  
- Seguir el menú para interactuar con el inventario.
 
## Estructura del proyecto
- inventory_manager_python/
  - main.py         # Código principal del gestor de inventario
  - inventory.json  # Archivo donde se guardan los productos (creado automáticamente)
  - README.md       # Este documento
 
## Notas
- Proyecto pensado para **junior Python**, ideal para aprender y demostrar habilidades básicas y medianas en programación.  
- Puede ser fácilmente extendido con nuevas funcionalidades, como reportes, exportación a CSV, manejo de precios totales, etc.
 
## Autor
**Ángel Guamán**  

 