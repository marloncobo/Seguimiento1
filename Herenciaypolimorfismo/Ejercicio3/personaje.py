class Personaje:
    def __init__(self, nombre, vida, velocidad, damage):
        self.nombre = nombre
        self.vida = vida
        self.velocidad = velocidad
        self.damage = damage

    def descripcion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Vida: {self.vida}")
        print(f"Velocidad: {self.velocidad}")
        print(f"Damage: {self.damage}")

class Mago(Personaje):
    def __init__(self, nombre, vida, velocidad, damage, magia):
        super().__init__(nombre, vida, velocidad, damage)
        self.magia = magia

    def descripcion(self):
        super().descripcion()
        print(f"Magia: {self.magia}")

class Espadachin(Personaje):
    def __init__(self, nombre, vida, velocidad, damage, habilidad_espada):
        super().__init__(nombre, vida, velocidad, damage)
        self.habilidad_espada = habilidad_espada

    def descripcion(self):
        super().descripcion()
        print(f"Habilidad con la espada: {self.habilidad_espada}")