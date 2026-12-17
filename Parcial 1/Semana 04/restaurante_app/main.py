"""Archivo principal de ejecución del sistema de gestión de restaurante."""

from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main() -> None:
    """Ejecuta una demostración básica del sistema de restaurante."""
    # 1. Crear la instancia del servicio Restaurante
    restaurante = Restaurante("Sabores del Sur")

    # 2. Crear productos (platos, bebidas y postres) y registrarlos
    encebollado = Producto("P001", "Encebollado Mixto", "Plato fuerte", 5.50)
    seco_pollo = Producto("P002", "Seco de Pollo", "Plato fuerte", 4.75)
    jugo_naranja = Producto("B001", "Jugo de Naranja Natural", "Bebida", 1.75)
    flan_coco = Producto("D001", "Flan de Coco", "Postre", 2.50, disponible=False)

    for producto in [encebollado, seco_pollo, jugo_naranja, flan_coco]:
        restaurante.registrar_producto(producto)

    # 3. Actualizar precio de un producto existente
    seco_pollo.actualizar_precio(5.00)

    # 4. Crear clientes y registrarlos en el restaurante
    cliente_1 = Cliente("1723456789", "Ana López", "0991234567")
    cliente_2 = Cliente("0918765432", "Carlos Mendoza", "0987654321")

    restaurante.registrar_cliente(cliente_1)
    restaurante.registrar_cliente(cliente_2)

    # 5. Mostrar resumen del restaurante y menú inicial
    print(restaurante)
    print()
    restaurante.mostrar_menu()
    print()

    # 6. Registrar pedidos para los clientes
    restaurante.asignar_producto_a_cliente("1723456789", "P001")
    restaurante.asignar_producto_a_cliente("1723456789", "B001")
    restaurante.asignar_producto_a_cliente("0918765432", "P002")

    # Intento de agregar un producto agotado
    agregado = restaurante.asignar_producto_a_cliente("0918765432", "D001")
    if not agregado:
        print("Aviso: No se pudo agregar 'Flan de Coco' porque está agotado.\n")

    # 7. Mostrar el estado final de los clientes y sus pedidos
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
