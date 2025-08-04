class Ingeniero:
    def __init__(self, nombre, sueldo, fisica, matematica):
        self.nombre = nombre
        self.sueldo = sueldo
        self.fisica = fisica
        self.matematica = matematica

    def promedio_habilidades(self):
        return (self.fisica + self.matematica) / 2

    def mostrar_info(self):
        print(f"Ingeniero: {self.nombre}")
        print(f"Sueldo: ${self.sueldo}")
        print(f"Promedio de habilidades técnicas: {self.promedio_habilidades()}")


class Ingsoftware(Ingeniero):
    def __init__(self, nombre, sueldo, fisica, matematica, programacion):
        super().__init__(nombre, sueldo, fisica, matematica)
        self.programacion = programacion

    def promedio_habilidades(self):
        return (self.fisica + self.matematica + self.programacion) / 3

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Nivel de programacion: {self.programacion}")


class Ingindustrial(Ingeniero):
    def __init__(self, nombre, sueldo, fisica, matematica, gestion):
        super().__init__(nombre, sueldo, fisica, matematica)
        self.gestion = gestion

    def promedio_habilidades(self):
        return (self.fisica + self.matematica + self.gestion) / 3

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Nivel de gestion: {self.gestion}")