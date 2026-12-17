"""Módulo que define la entidad Producto del restaurante."""


class Producto:
    """Representa un plato, bebida o producto disponible en el restaurante."""

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        disponible: bool = True,
    ) -> None:
        """Inicializa un nuevo producto con sus datos básicos."""
        if precio < 0:
            raise ValueError("El precio del producto no puede ser negativo.")

        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = float(precio)
        self.disponible = disponible

    def actualizar_precio(self, nuevo_precio: float) -> None:
        """Actualiza el precio del producto validando que no sea negativo."""
        if nuevo_precio < 0:
            raise ValueError("El nuevo precio no puede ser negativo.")
        self.precio = float(nuevo_precio)

    def cambiar_disponibilidad(self, disponible: bool) -> None:
        """Cambia el estado de disponibilidad del producto en el menú."""
        self.disponible = disponible

    def __str__(self) -> str:
        """Devuelve una representación legible del producto."""
        estado = "Disponible" if self.disponible else "Agotado"
        return (
            f"[{self.codigo}] {self.nombre} ({self.categoria}) - "
            f"${self.precio:.2f} [{estado}]"
        )
