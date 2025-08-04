class Figura:
    def __init__(self, nombre):
        self.nombre = nombre

    def area(self):
        return 0

class Cuadrado(Figura):
    def __init__(self, nombre, lado):
        super().__init__(nombre)
        self.lado = lado

    def area(self):
        return self.lado * self.lado

class Circulo(Figura):
    def __init__(self, nombre, radio):
        super().__init__(nombre)
        self.radio = radio

    def area(self):
        return 3.14 * self.radio * self.radio