#CLASE ANIMAL
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre #Nombre del animal

    def sonido(self):
        pass #Metodo que sera sobrescrito por las clases hijas

    def descripcion(self):
        return f"Soy un animal llmado {self.nombre}"
# CLASE HIJA PERRO
class Perro(Animal):
    def __init__(self, nombre, raza):
        super().__init__(nombre)
        self.raza = raza

    def sonido(self):
        return "Guau Guau"

    def descripcion(self):
        return f"Soy un perro llamado {self.nombre}, de raza {self.raza}"


# CLASE HIJA GATO
class Gato(Animal):
    def __init__(self, nombre, color):
        super().__init__(nombre)
        self.color = color

    def sonido(self):
        return "miau miau"

    def descripcion(self):
        return f"Soy un gato llamado {self.nombre}, de color {self.color}"


#FUNCINO PARA PROBAR ANIMALES
def probar_animal(animal):
    print(animal.descripcion())
    print("Sonido: ",animal.sonido())