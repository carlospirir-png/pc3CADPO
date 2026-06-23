#Importamos las clases perro, gato y la funcion probar_animal
from animales_E1CADPO import Perro, Gato, probar_animal

def main():
    while True:
        import pyfiglet
        from colorama import init, Fore, Back, Style
        init()
        titulo = pyfiglet.figlet_format("CARLOS")
        print(Fore.RED + titulo + Style.RESET_ALL)

        #MENU PARA ELEGIR OPCIONES
        menu = """
        PROGRAMA DE ANIMALES 
        1 - Crear perro 
        2- Crear Gato
        3 - Salir 
        Ingrese una opcion: """

        #SE INGRESA LA OPCION
        opcion = input(menu)
        if opcion == "1":
            nombre = input("Ingrese el nombre del perro: ")
            raza = input("Ingrese la raza del perro: ")
            perro = Perro(nombre, raza)
            probar_animal(perro)

        elif opcion == "2":
            nombre = input("Ingrese el nombre del gato: ")
            color = input("Ingrese el color del gato: ")
            gato = Gato(nombre, color)
            probar_animal(gato)
        elif opcion == "3":
            print("Cerrando sistema..")
            break
        else:
            print("Opcion incorrecta intente de nuevo")

#SE MANDA A LLAMAR EL MAIN
if __name__ == '__main__':
    main()