class Cliente:
    def __init__(self, nombre, edad, telefono=""):
        self.nombre = nombre
        self.edad = edad
        self.telefono = telefono

    def __str__(self):
        return f"{self.nombre} | {self.edad} años"