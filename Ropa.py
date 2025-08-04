from Producto import Producto

class Ropa(Producto):
    def __init__(self, nombre, precio, cantidad, talla):
        super().__init__(nombre, precio, cantidad)
        self.talla = talla

    def mostrar_informacion(self):
        print(f"Ropa: {self.nombre}, Talla: {self.talla}, Precio: ${self.precio}, Cantidad: {self.cantidad}")
