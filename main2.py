# ------------------------------------------
#            A L E S S A N D R A
# ------------------------------------------
import pyfiglet
from colorama import init, Fore, Back, Style
init()
from rich.console import Console
console = Console()
from E2_AJQ import Rectangulo, Circulo, probar_figura
def main():
    while True:
        menu = """ 
        AREA Y PERIMETRO DE FIGURAS GEOMETRICAS
        1 - Rectangulo
        2 - Circulo
        3 - Salir
        Ingrese una Opcion: """
        opcion = input(menu)
        if opcion == '1':
            base = float(input(Fore.LIGHTGREEN_EX + ' 🔅 Ingrese Base: '))
            altura = float(input(Fore.LIGHTGREEN_EX + ' 🔅 Ingrese Altura: '))
            r = Rectangulo(base, altura)
            probar_figura(r)
        elif opcion == '2':
            radio = float(input(Fore.LIGHTGREEN_EX + ' 🔅Ingrese Radio: '))
            c = Circulo(radio)
            probar_figura(c)
        elif opcion == '3':
            print(Fore.LIGHTYELLOW_EX + ' 👋 Cerrando sistema')
            break
        else:
            print( Fore.LIGHTRED_EX + ' ✖️ Opcion incorrecta')
if __name__ == '__main__':
    main()