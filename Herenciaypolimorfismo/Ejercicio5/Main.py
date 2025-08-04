from figura import Cuadrado
from figura import Circulo

cuadrado = Cuadrado("Cuadrado", 10)
print(f"Figura: {cuadrado.nombre}\nArea: {cuadrado.area()}\n")
circulo = Circulo("Circulo", 5)
print(f"Figura: {circulo.nombre}\nArea: {circulo.area()}\n")