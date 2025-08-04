from Producto import Producto

class Electronico(Producto):
    def __init__(self, nombre, precio, cantidad, marca):
        super().__init__(nombre, precio, cantidad)
        self.marca = marca

    def mostrar_informacion(self):
        print(f"Electrónico: {self.nombre}, Marca: {self.marca}, Precio: ${self.precio}, Cantidad: {self.cantidad}")
