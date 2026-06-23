import pyfiglet
from colorama import init , Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

class Universidad:
    def __init__(self, Nombre):
        self.Nombre = Nombre

# Clase Carrera (especialidad del estudiante)
class Carrera:
    def carrera(self, especialidad):
        self.especialidad = especialidad

# clase Estudiante que hereda de Universidad y Carrera
class Estudiante(Universidad, Carrera):

    def datos(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

        # Imprimir los datos completos del estudiante
        print(
            f"El nombre del estudiante es {self.nombre}, tiene {self.edad} años, "
            f"su especialidad es {self.especialidad}. Estudia en la Universidad {self.Nombre}."
        )

# Crear objeto Estudiante
persona = Estudiante("Harvard")

# Asignar la especialidad
persona.carrera("Ingeniería en sistema")

# Asignar nombre y edad, e imprimir
persona.datos(nombre="carlos", edad=16)