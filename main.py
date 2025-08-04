from Electronico import Electronico
from Alimento import Alimento
from Ropa import Ropa

def main():
    inventario = [
        Electronico("Laptop", 1500.0, 5, "HP"),
        Alimento("Pan", 1.5, 30, "2025-09-01"),
        Ropa("Chaqueta", 60.0, 10, "L")
    ]

    for producto in inventario:
        producto.mostrar_informacion()  # Aquí se aplica el polimorfismo

if __name__ == "__main__":
    main()
