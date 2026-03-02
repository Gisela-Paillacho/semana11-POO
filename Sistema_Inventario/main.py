# main.py

from .servicios.inventario import Inventario
from ..models.producto import Producto


def mostrar_menu():
    print("\n===== SISTEMA AVANZADO DE INVENTARIO =====")
    print("1. Añadir producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto")
    print("5. Mostrar todos")
    print("6. Guardar y salir")


def main():
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            id_producto = input("ID: ")
            nombre = input("Nombre: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))

            producto = Producto(id_producto, nombre, cantidad, precio)
            if inventario.añadir_producto(producto):
                print("✅ Producto añadido.")
            else:
                print("❌ El producto ya existe.")

        elif opcion == "2":
            id_producto = input("ID a eliminar: ")
            if inventario.eliminar_producto(id_producto):
                print("✅ Producto eliminado.")
            else:
                print("❌ No encontrado.")

        elif opcion == "3":
            id_producto = input("ID a actualizar: ")
            cantidad = int(input("Nueva cantidad: "))
            precio = float(input("Nuevo precio: "))

            if inventario.actualizar_producto(id_producto, cantidad, precio):
                print("✅ Producto actualizado.")
            else:
                print("❌ No encontrado.")

        elif opcion == "4":
            nombre = input("Nombre a buscar: ")
            resultados = inventario.buscar_por_nombre(nombre)

            if resultados:
                for p in resultados:
                    print(f"{p.get_id()} | {p.get_nombre()} | {p.get_cantidad()} | ${p.get_precio()}")
            else:
                print("❌ No se encontraron productos.")

        elif opcion == "5":
            productos = inventario.obtener_todos()
            if not productos:
                print("Inventario vacío.")
            else:
                for p in productos:
                    print(f"{p.get_id()} | {p.get_nombre()} | {p.get_cantidad()} | ${p.get_precio()}")

        elif opcion == "6":
            inventario.guardar()
            print("💾 Cambios guardados. Saliendo...")
            break

        else:
            print("❌ Opción inválida.")


if __name__ == "__main__":
    main()