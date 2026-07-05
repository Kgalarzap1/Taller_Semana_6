# platillo.py
# Clase hija que representa una comida o plato del restaurante.
# Hereda los atributos comunes de Producto y agrega un atributo
# propio: tipo_platillo (por ejemplo: entrada, plato fuerte, postre).

from modelos.producto import Producto


class Platillo(Producto):
    def __init__(self, nombre, precio, tipo_platillo, disponible=True):
        # Reutiliza el constructor de la clase padre con super()
        super().__init__(nombre, precio, disponible)
        self.tipo_platillo = tipo_platillo

    def mostrar_informacion(self):
        """
        Sobrescribe el método de la clase padre para mostrar
        información específica de un platillo (polimorfismo).
        """
        estado = "Disponible" if self.disponible else "No disponible"
        return (f"[Platillo] {self.nombre} | Tipo: {self.tipo_platillo} "
                f"| Precio: ${self.obtener_precio():.2f} | Estado: {estado}")
