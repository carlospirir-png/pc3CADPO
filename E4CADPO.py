import pyfiglet
from colorama import init , Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

class Persona:

    # Constructor: permite crear el objeto con valores vacios o inicializados
    def __init__(self, nombre="", edad=0, dpi=""):
        self._nombre = nombre      # Atributo privado
        self._edad = edad          # Atributo privado
        self._dpi = dpi            # Atributo privado



    # Getters (obtener valores)


    def get_nombre(self):
        return self._nombre

    def get_edad(self):
        return self._edad

    def get_dpi(self):
        return self._dpi


    # --------------------------
    # Setters (asignar valores con validación)
    # --------------------------

    def set_nombre(self, nombre):
        # Validar que no esté vacío y solo contenga letras
        if nombre.strip() and nombre.replace(" ", "").isalpha():
            self._nombre = nombre
        else:
            print("Error: El nombre debe contener solo letras y no estar vacío.")

    def set_edad(self, edad):
        # Validar que sea un número entero y positivo
        if isinstance(edad, int) and edad >= 0:
            self._edad = edad
        else:
            print("Error: La edad debe ser un número entero positivo.")

    def set_dpi(self, dpi):
        # Validar que el DPI tenga solo dígitos y 13 caracteres
        if dpi.isdigit() and len(dpi) == 13:
            self._dpi = dpi
        else:
            print("Error: El DPI debe tener 13 dígitos numéricos.")


    # --------------------------
    # Métodos adicionales
    # --------------------------

    def mostrar(self):
        """Muestra los datos de la persona."""
        print(f"Nombre: {self._nombre}")
        print(f"Edad: {self._edad}")
        print(f"DPI: {self._dpi}")

    def esMayorDeEdad(self):
        """Devuelve True si es mayor de edad, False si no."""
        return self._edad >= 18


# Crear objeto persona vacío
p1 = Persona()

# Asignar valores usando setters
p1.set_nombre("Carlos")
p1.set_edad(20)
p1.set_dpi("1234567890123")

# Mostrar los datos
p1.mostrar()

# Verificar si es mayor de edad
print("¿Es mayor de edad?:", p1.esMayorDeEdad())


# Crear objeto con valores iniciales
p2 = Persona(nombre="Ana", edad=16, dpi="9876543210123")

p2.mostrar()
print("¿Es mayor de edad?:", p2.esMayorDeEdad())