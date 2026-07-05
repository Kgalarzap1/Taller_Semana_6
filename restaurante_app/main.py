# main.py
# Punto de arranque del programa. Aquí se crean los objetos
# Platillo y Bebida, se agregan al servicio Restaurante y se
# muestra la información en consola.

from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


def main():
    # Se crea el restaurante que administrará los productos
    restaurante = Restaurante("Restaurante El Buen Sabor")

    # Creación de dos objetos de tipo Platillo
    platillo1 = Platillo("Seco de pollo", 6.50, "Plato fuerte")
    platillo2 = Platillo("Ensalada de frutas", 3.00, "Postre")

    # Creación de dos objetos de tipo Bebida
    bebida1 = Bebida("Jugo de naranja", 1.50, 300)
    bebida2 = Bebida("Gaseosa Cola", 1.20, 500)

    # Se agregan los productos a la lista del restaurante
    restaurante.agregar_producto(platillo1)
    restaurante.agregar_producto(platillo2)
    restaurante.agregar_producto(bebida1)
    restaurante.agregar_producto(bebida2)

    # Se muestra el menú completo (aquí se evidencia el polimorfismo)
    restaurante.mostrar_menu()

    # Ejemplo de encapsulación: se intenta cambiar el precio
    # con un valor inválido y luego con uno válido
    print("\nProbando encapsulación en el atributo precio:")
    platillo1.cambiar_precio(-5)     # Debe mostrar un error de validación
    platillo1.cambiar_precio(7.00)   # Cambio válido
    print(f"Nuevo precio de {platillo1.nombre}: ${platillo1.obtener_precio():.2f}")


if __name__ == "__main__":
    main()
