# producto.py
# Clase padre que representa un producto general del restaurante.
# Contiene los atributos comunes a cualquier producto: nombre, precio
# y disponibilidad. El atributo precio está encapsulado para evitar
# que se modifique directamente sin validación.

class Producto:
    def __init__(self, nombre, precio, disponible=True):
        self.nombre = nombre
        # Atributo encapsulado: se protege con doble guion bajo
        self.__precio = precio
        self.disponible = disponible

    def obtener_precio(self):
        """Devuelve el precio actual del producto."""
        return self.__precio

    def cambiar_precio(self, nuevo_precio):
        """Modifica el precio validando que sea un valor positivo."""
        if nuevo_precio <= 0:
            print(f"Error: el precio de '{self.nombre}' no puede ser negativo ni cero.")
        else:
            self.__precio = nuevo_precio

    def mostrar_informacion(self):
        """
        Método base que será sobrescrito por las clases hijas
        (Platillo y Bebida) para demostrar polimorfismo.
        """
        estado = "Disponible" if self.disponible else "No disponible"
        return f"Producto: {self.nombre} | Precio: ${self.obtener_precio():.2f} | Estado: {estado}"
