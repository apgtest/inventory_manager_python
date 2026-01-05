# inventory_manager_python/main.py
 
import json  # Para guardar y leer los datos en archivo JSON
import os    # Para verificar si existe el archivo
 
# Lista principal donde almacenamos los productos
inventario = []
 
# Nombre del archivo donde guardaremos los datos
ARCHIVO = "inventory.json"
 
# =========================
# Funciones de soporte
# =========================
 
def cargar_inventario():
    """Carga los productos desde el archivo JSON si existe"""
    global inventario
    if os.path.exists(ARCHIVO):
        try:
            with open(ARCHIVO, "r") as f:
                inventario = json.load(f)
        except Exception as e:
            print(f"Error al leer el archivo: {e}")
            inventario = []
    else:
        inventario = []
 
def guardar_inventario():
    """Guarda los productos actuales en el archivo JSON"""
    try:
        with open(ARCHIVO, "w") as f:
            json.dump(inventario, f, indent=4)
    except Exception as e:
        print(f"Error al guardar el inventario: {e}")
 
# =========================
# Funciones principales
# =========================
 
def mostrar_menu():
    """Muestra las opciones del menú principal"""
    print("\n--- Gestor de Inventario ---")
    print("1. Agregar producto")
    print("2. Ver inventario")
    print("3. Buscar producto")
    print("4. Modificar cantidad")
    print("5. Eliminar producto")
    print("6. Salir")
 
def agregar_producto():
    """Permite agregar un producto al inventario"""
    nombre = input("Ingrese nombre del producto: ").strip()
    if not nombre:
        print("Nombre inválido.")
        return
    try:
        cantidad = int(input("Ingrese cantidad: "))
        precio = float(input("Ingrese precio unitario: "))
    except ValueError:
        print("Cantidad o precio inválido.")
        return
    producto = {
        "nombre": nombre,
        "cantidad": cantidad,
        "precio": precio
    }
    inventario.append(producto)
    guardar_inventario()
    print(f"Producto '{nombre}' agregado con éxito.")
 
def ver_inventario():
    """Muestra todos los productos con sus detalles"""
    if not inventario:
        print("Inventario vacío.")
        return
    print("\n--- Inventario ---")
    for i, producto in enumerate(inventario, start=1):
        print(f"{i}. {producto['nombre']} - Cantidad: {producto['cantidad']} - Precio: {producto['precio']}")
 
def buscar_producto():
    """Busca un producto por nombre"""
    busqueda = input("Ingrese nombre a buscar: ").strip().lower()
    resultados = [p for p in inventario if busqueda in p['nombre'].lower()]
    if resultados:
        print("Productos encontrados:")
        for p in resultados:
            print(f"- {p['nombre']} | Cantidad: {p['cantidad']} | Precio: {p['precio']}")
    else:
        print("No se encontraron productos.")
 
def modificar_cantidad():
    """Permite modificar la cantidad de un producto"""
    ver_inventario()
    try:
        index = int(input("Ingrese el número del producto a modificar: ")) - 1
        if 0 <= index < len(inventario):
            nueva_cantidad = int(input("Ingrese nueva cantidad: "))
            inventario[index]['cantidad'] = nueva_cantidad
            guardar_inventario()
            print(f"Cantidad actualizada para '{inventario[index]['nombre']}'.")
        else:
            print("Número de producto inválido.")
    except ValueError:
        print("Entrada inválida.")
 
def eliminar_producto():
    """Elimina un producto del inventario"""
    ver_inventario()
    try:
        index = int(input("Ingrese el número del producto a eliminar: ")) - 1
        if 0 <= index < len(inventario):
            nombre = inventario[index]['nombre']
            inventario.pop(index)
            guardar_inventario()
            print(f"Producto '{nombre}' eliminado.")
        else:
            print("Número de producto inválido.")
    except ValueError:
        print("Entrada inválida.")
 
# =========================
# Función principal
# =========================
 
def main():
    cargar_inventario()  # Cargamos datos al iniciar
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        if opcion == '1':
            agregar_producto()
        elif opcion == '2':
            ver_inventario()
        elif opcion == '3':
            buscar_producto()
        elif opcion == '4':
            modificar_cantidad()
        elif opcion == '5':
            eliminar_producto()
        elif opcion == '6':
            print("Saliendo del gestor de inventario.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")
 
# =========================
# Ejecutar el programa
# =========================
if __name__ == "__main__":
    main()