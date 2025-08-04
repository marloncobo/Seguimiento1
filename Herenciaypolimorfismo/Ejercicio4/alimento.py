class Alimento:
    def __init__(self, nombre, proteinas, textura, vitaminas):
        self.nombre = nombre
        self.proteinas = proteinas
        self.textura = textura
        self.vitaminas = vitaminas

    def es_saludable(self):
        return self.proteinas > 5 and self.vitaminas > 3

    def valor_nutricional(self):
        return self.proteinas + self.vitaminas

    def descripcion(self):
        print(f"Curación +2")
        print(f"Valor nutricional: {self.valor_nutricional()}")


class Vegetal(Alimento):
    def __init__(self, nombre, proteinas, textura, vitaminas, fibra):
        super().__init__(nombre, proteinas, textura, vitaminas)

    def descripcion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Fuerza +2")
        super().descripcion()

class Carne(Alimento):
    def __init__(self, nombre, proteinas, textura, vitaminas, coccion):
        super().__init__(nombre, proteinas, textura, vitaminas)
        self.coccion = coccion

    def descripcion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Resistencia +3")
        super().descripcion()
