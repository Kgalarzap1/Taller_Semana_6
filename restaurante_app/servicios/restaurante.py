# restaurante.py
# Clase de servicio encargada de administrar la lista de productos
# registrados (platillos y bebidas) y de mostrar su información.

class Restaurante:
    def __init__(self, nombre_restaurante):
        self.nombre_restaurante = nombre_restaurante
        self.productos = []  # Lista que almacenará objetos Platillo y Bebida

    def agregar_producto(self, producto):
        """Agrega un producto (Platillo o Bebida) a la lista del restaurante."""
        self.productos.append(producto)
        print(f"Producto agregado: {producto.nombre}")

    def mostrar_menu(self):
        """
        Recorre la lista de productos y ejecuta mostrar_informacion()
        en cada uno. Aquí se evidencia el polimorfismo: el mismo
        método se comporta distinto según si el objeto es Platillo o Bebida.
        """
        print(f"\n===== MENÚ - {self.nombre_restaurante} =====")
        if not self.productos:
            print("No hay productos registrados todavía.")
            return

        for producto in self.productos:
            print(producto.mostrar_informacion())
        print("=" * 40)
