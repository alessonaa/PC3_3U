# ------------------------------------------
#            A L E S S A N D R A
# ------------------------------------------
import pyfiglet
from colorama import init, Fore, Back, Style
init()
from rich.console import Console
console = Console()
# importamos las clases perro, gato y la funcion probar_animal
from E1_AJQ import Perro, Gato, probar_animal
def main():
    while True:
        menu = Fore.YELLOW + """
        PROGRAMA DE ANIMALES
        1 - Crear perro
        2 - Crear gato
        3 - Salir
        Ingrese una opcion:  """
        opcion = input(menu)
        # condicion if para la realizacion del menu
        if opcion == '1':
            nombre = input(Fore.BLUE + " 🐕. Ingrese el nombre del perro: ")
            raza = input( Fore.CYAN +" 🐾. Ingrese la raza del perro: ")
            perro = Perro(nombre, raza)
            probar_animal(perro)
        elif opcion == '2':
            nombre = input(Fore.MAGENTA + " 🐈. Ingrese el nombre del gato: ")
            color = input(Fore.LIGHTMAGENTA_EX +" 🐱. Ingrese el color del gato: ")
            gato = Gato(nombre, color)
            probar_animal(gato)
        elif opcion == '3':
            print(Fore.LIGHTYELLOW_EX + " Gracias por usar el programa ! 💌")
            break
        else:
            print(Fore.LIGHTRED_EX + " >. Opcion invalida, intente de nuevo ✖️")
if __name__ == "__main__":
    main()
