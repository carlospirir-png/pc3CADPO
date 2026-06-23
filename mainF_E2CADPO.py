from figuras_E2CADPO import Rectangulo, Circulo, probar_figura

#SE CREA EL METODEO MAIN DONDE SE EJECUTARA
def main():
    import pyfiglet
    from colorama import init, Fore, Back, Style
    init()
    titulo = pyfiglet.figlet_format("CARLOS")
    print(Fore.RED + titulo + Style.RESET_ALL)

    while True:
        #MENU PARA ELEGIR LAS OPCIONES
        menu = """"
        AREA Y PERIMETRO DE FIGURAS GEOMETRICAS
        1 - Rectangulo 
        2 - Circulo 
        3- Salir 
        Ingrese una opcion: """

        #SE INGRESA LA OPCION
        opcion = input(menu)
        if opcion == "1":
            #SE OPERA
            base = float(input("Ingrese base: "))
            altura = float(input("Ingrese la altura"))
            r = Rectangulo(base, altura)
            probar_figura(r)
        elif opcion == "2":
            radio = float(input("Ingrese el radio: "))
            c = Circulo(radio)
            probar_figura(c)

        elif opcion == "3":
            #SE TERMINA EL BUCLE
            print("Cerrando sistema")
            break
        else:
            print("Opcion incorrecta")

#SE LLAMA AL MAIN
if __name__ == '__main__':
     main()