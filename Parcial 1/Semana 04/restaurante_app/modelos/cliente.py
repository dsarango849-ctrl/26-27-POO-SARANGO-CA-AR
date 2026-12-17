"""Módulo que define la entidad Cliente del restaurante."""

from modelos.producto import Producto


class Cliente:
    """Representa a una persona que realiza o consume un pedido en el restaurante."""

    def __init__(self, cedula: str, nombre: str, telefono: str) -> None:
        """Inicializa un nuevo cliente con su identificación y pedido vacío."""
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono
        self.pedido_actual: list[Producto] = []

    def agregar_producto(self, producto: Producto) -> bool:
        """Agrega un producto al pedido actual si se encuentra disponible."""
        if not producto.disponible:
            return False
        self.pedido_actual.append(producto)
        return True

    def calcular_total(self) -> float:
        """Calcula el monto total de los productos en el pedido actual."""
        return sum(producto.precio for producto in self.pedido_actual)

    def limpiar_pedido(self) -> None:
        """Vacía la lista de productos del pedido actual."""
        self.pedido_actual.clear()

    def __str__(self) -> str:
        """Devuelve una representación legible del cliente y su pedido."""
        cantidad = len(self.pedido_actual)
        total = self.calcular_total()
        return (
            f"Cliente: {self.nombre} (Cédula: {self.cedula}, Tel: {self.telefono}) | "
            f"Productos en pedido: {cantidad} | Total: ${total:.2f}"
        )
