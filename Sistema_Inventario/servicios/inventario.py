# services/inventario.py

import json
import os
from modelos.producto import Producto


class Inventario:
    def __init__(self, ruta_archivo="data/inventario.json"):
        self.productos = {}  # Diccionario: ID → Producto
        self.ruta_archivo = ruta_archivo
        self.cargar()

    # =============================
    # OPERACIONES CRUD
    # =============================

    def añadir_producto(self, producto):
        if producto.get_id() in self.productos:
            return False
        self.productos[producto.get_id()] = producto
        return True

    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            return True
        return False

    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        if id_producto not in self.productos:
            return False

        if cantidad is not None:
            self.productos[id_producto].set_cantidad(cantidad)

        if precio is not None:
            self.productos[id_producto].set_precio(precio)

        return True

    def buscar_por_nombre(self, nombre):
        return [
            p for p in self.productos.values()
            if nombre.lower() in p.get_nombre().lower()
        ]

    def obtener_todos(self):
        return list(self.productos.values())

    # =============================
    # ARCHIVOS
    # =============================

    def guardar(self):
        os.makedirs("data", exist_ok=True)
        with open(self.ruta_archivo, "w") as f:
            json.dump(
                {id: p.to_dict() for id, p in self.productos.items()},
                f,
                indent=4
            )

    def cargar(self):
        if not os.path.exists(self.ruta_archivo):
            return

        with open(self.ruta_archivo, "r") as f:
            datos = json.load(f)
            for id_producto, data in datos.items():
                self.productos[id_producto] = Producto.from_dict(data)