# Restaurante App - Sistema Orientado a Objetos en Python

**Estudiante:** Kleber Pastor Galarza Pino

## Descripción del sistema

Este proyecto es una versión mejorada de **restaurante_app**, desarrollada
aplicando los principios fundamentales de la Programación Orientada a
Objetos: **herencia**, **encapsulación** y **polimorfismo**. El sistema
representa productos disponibles en un restaurante (platillos y bebidas)
y permite registrarlos y mostrar su información mediante una clase de
servicio llamada `Restaurante`.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py     # Clase padre Producto
│   ├── platillo.py      # Clase hija Platillo
│   └── bebida.py        # Clase hija Bebida
├── servicios/
│   ├── __init__.py
│   └── restaurante.py   # Clase de servicio Restaurante
└── main.py               # Punto de arranque del programa
```

- **modelos/producto.py:** contiene la clase padre `Producto`, con los
  atributos comunes: nombre, precio (encapsulado) y disponibilidad.
- **modelos/platillo.py:** contiene la clase `Platillo`, que hereda de
  `Producto` y agrega el atributo propio `tipo_platillo`.
- **modelos/bebida.py:** contiene la clase `Bebida`, que hereda de
  `Producto` y agrega el atributo propio `volumen_ml`.
- **servicios/restaurante.py:** contiene la clase `Restaurante`, que
  administra una lista de productos y muestra la información registrada.
- **main.py:** punto de arranque del programa, donde se crean los
  objetos, se agregan al restaurante y se muestran los resultados.

## Relación de herencia aplicada

Se implementó la jerarquía `Producto → Platillo` y `Producto → Bebida`.
Ambas clases hijas usan `super().__init__()` para reutilizar el
constructor de la clase padre y heredar los atributos comunes (nombre,
precio, disponibilidad), agregando además su propio atributo específico.

## Atributo encapsulado

El atributo `precio` de la clase `Producto` está encapsulado como
`__precio` (privado). Su acceso y modificación se controlan mediante los
métodos `obtener_precio()` y `cambiar_precio()`, este último con una
validación que impide asignar precios negativos o iguales a cero.

## Polimorfismo

El método `mostrar_informacion()` se define en la clase padre `Producto`
y se **sobrescribe** en las clases `Platillo` y `Bebida`, cada una
mostrando información distinta según su tipo. Al recorrer la lista de
productos en `Restaurante.mostrar_menu()`, se ejecuta el mismo método
(`mostrar_informacion()`) sobre objetos diferentes, y cada uno responde
según su propia implementación, lo cual demuestra el polimorfismo.

## Reflexión

Aplicar los principios de la POO en un proyecto modular permite que el
código sea más organizado, reutilizable y fácil de mantener. La herencia
evita duplicar atributos comunes entre Platillo y Bebida, la
encapsulación protege datos sensibles como el precio de modificaciones
no controladas, y el polimorfismo permite tratar distintos tipos de
productos de manera uniforme sin necesidad de escribir código repetido
para cada uno. Esta forma de estructurar un sistema facilita su
crecimiento futuro, por ejemplo, si se quisiera agregar un nuevo tipo de
producto como "Postre" o "Combo", bastaría con crear una nueva clase hija
sin modificar el resto del sistema.

## Cómo ejecutar el programa

```bash
python3 main.py
```
