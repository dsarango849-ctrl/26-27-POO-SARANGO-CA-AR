"""Módulo de servicio que administra los productos y clientes del restaurante."""

from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Administra el catálogo de productos y los clientes registrados."""

    def __init__(self, nombre: str) -> None:
        """Inicializa el restaurante con su nombre y listas vacías."""
        self.nombre = nombre
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> bool:
        """Registra un producto si su código no existe previamente."""
        if self.buscar_producto(producto.codigo) is not None:
            return False
        self.productos.append(producto)
        return True

    def buscar_producto(self, codigo: str) -> Producto | None:
        """Busca y devuelve un producto por su código, o None si no existe."""
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def registrar_cliente(self, cliente: Cliente) -> bool:
        """Registra un cliente si su cédula no existe previamente."""
        if self.buscar_cliente(cliente.cedula) is not None:
            return False
        self.clientes.append(cliente)
        return True

    def buscar_cliente(self, cedula: str) -> Cliente | None:
        """Busca y devuelve un cliente por su cédula, o None si no existe."""
        for cliente in self.clientes:
            if cliente.cedula == cedula:
                return cliente
        return None

    def asignar_producto_a_cliente(self, cedula: str, codigo_producto: str) -> bool:
        """Asigna un producto disponible del menú al pedido de un cliente registrado."""
        cliente = self.buscar_cliente(cedula)
        producto = self.buscar_producto(codigo_producto)
        if cliente is None or producto is None:
            return False
        return cliente.agregar_producto(producto)

    def mostrar_menu(self) -> None:
        """Imprime en consola todos los productos registrados en el menú."""
        print(f"--- Menú de {self.nombre} ---")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for producto in self.productos:
            print(f"  {producto}")

    def mostrar_clientes(self) -> None:
        """Imprime en consola los clientes registrados y el resumen de sus pedidos."""
        print(f"--- Clientes de {self.nombre} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes:
            print(f"  {cliente}")
            for item in cliente.pedido_actual:
                print(f"    - {item.nombre}: ${item.precio:.2f}")

    def __str__(self) -> str:
        """Devuelve un resumen general del estado del restaurante."""
        return (
            f"Restaurante '{self.nombre}' | "
            f"Productos registrados: {len(self.productos)} | "
            f"Clientes registrados: {len(self.clientes)}"
        )
