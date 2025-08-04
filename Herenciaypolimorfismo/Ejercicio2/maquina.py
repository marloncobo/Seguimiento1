class Maquina:
    def __init__(self, nombre, consumo, costo):
        self.nombre = nombre
        self.consumo = consumo
        self.costo = costo

    def descripcion(self):
        print(f"Nombre producto: {self.nombre}")
        print(f"Costo producto: {self.costo}")
        print(f"Consumo: {self.consumo}")


class Licuadora(Maquina):
    def __init__(self, nombre, consumo, costo, velocidadhaspas):
        super().__init__(nombre, consumo, costo)
        self.velocidadhaspas = velocidadhaspas

    def descripcion(self):
        super().descripcion()
        print(f"Velocidad: {self.velocidadhaspas}")

class Computadora(Maquina):
    def __init__(self, nombre, consumo, costo, rendimiento):
        super().__init__(nombre, consumo, costo)
        self.rendimiento = rendimiento

    def descripcion(self):
        super().descripcion()
        print(f"Rendimiento: {self.rendimiento}")