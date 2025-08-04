from abc import ABC, abstractmethod

class Producto(ABC):
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    @abstractmethod
    def mostrar_informacion(self):
        pass
