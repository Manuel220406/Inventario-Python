from Producto import Producto

class Alimento(Producto):
    def __init__(self, nombre, precio, cantidad, fecha_expiracion):
        super().__init__(nombre, precio, cantidad)
        self.fecha_expiracion = fecha_expiracion

    def mostrar_informacion(self):
        print(f"Alimento: {self.nombre}, Expira: {self.fecha_expiracion}, Precio: ${self.precio}, Cantidad: {self.cantidad}")
