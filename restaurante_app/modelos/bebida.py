# bebida.py
# Clase hija que representa una bebida disponible en el restaurante.
# Hereda los atributos comunes de Producto y agrega un atributo
# propio: volumen_ml (volumen de la bebida en mililitros).

from modelos.producto import Producto


class Bebida(Producto):
    def __init__(self, nombre, precio, volumen_ml, disponible=True):
        # Reutiliza el constructor de la clase padre con super()
        super().__init__(nombre, precio, disponible)
        self.volumen_ml = volumen_ml

    def mostrar_informacion(self):
        """
        Sobrescribe el método de la clase padre para mostrar
        información específica de una bebida (polimorfismo).
        """
        estado = "Disponible" if self.disponible else "No disponible"
        return (f"[Bebida] {self.nombre} | Volumen: {self.volumen_ml}ml "
                f"| Precio: ${self.obtener_precio():.2f} | Estado: {estado}")
