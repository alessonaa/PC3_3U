# ------------------------------------------
#            A L E S S A N D R A
# ------------------------------------------
import math
import pyfiglet
from colorama import init, Fore, Back, Style
init()
from rich.console import Console
console = Console()
titulo = pyfiglet.figlet_format("- A l e s s i t a - ")
print(Fore.CYAN + titulo + Style.RESET_ALL)

class Persona:
    # Constructor que permite crear el objeto con valores vacíos o inicializados
    def __init__(self, nombre="", edad=0, dpi=""):
        self._nombre = nombre      # Atributo privado
        self._edad = edad          # Atributo privado
        self._dpi = dpi            # Atributo privado
    # ------------------------------------
    #            G e t t e r s
    # ------------------------------------
    def get_nombre(self):
        return self._nombre
    def get_edad(self):
        return self._edad
    def get_dpi(self):
        return self._dpi
    # ------------------------------------
    #           S e t t e r s
    # ------------------------------------
    def set_nombre(self, nombre):
        # Validar que no esté vacío y solo contenga letras
        if nombre.strip() and nombre.replace(" ", "").isalpha():
            self._nombre = nombre
        else:
            print( Fore.RED + " ⚠️ Error: El nombre debe contener solo letras y no estar vacío.")
    def set_edad(self, edad):
        # Validar que sea un número entero y positivo
        if isinstance(edad, int) and edad >= 0:
            self._edad = edad
        else:
            print(Fore.LIGHTRED_EX + " ❎ Error: La edad debe ser un número entero positivo.")
    def set_dpi(self, dpi):
        # Validar que el DPI tenga solo dígitos y 13 caracteres
        if dpi.isdigit() and len(dpi) == 13:
            self._dpi = dpi
        else:
            print( Fore.RED + " ✖️ Error: El DPI debe tener 13 dígitos numéricos.")
    # -------------------------------------------
    #   M é t o d o s   a d i c i o n a l e s
    # -------------------------------------------
    def mostrar(self):
        """Muestra los datos de la persona."""
        print(Fore.LIGHTMAGENTA_EX + f" 💮 Nombre: {self._nombre}")
        print(Fore.LIGHTMAGENTA_EX + f" 🍥 Edad: {self._edad}")
        print(Fore.LIGHTMAGENTA_EX + f" 🌟 DPI: {self._dpi}")
    def esMayorDeEdad(self):
        """Devuelve True si es mayor de edad, False si no."""
        return self._edad >= 18
# Crear objeto persona vacío
p1 = Persona()
# Asignar valores usando setters
p1.set_nombre("Alessita")
p1.set_edad(16)
p1.set_dpi("1234567890101")
# Mostrar los datos
p1.mostrar()
# Verificar si es mayor de edad
print(Fore.YELLOW + " 🤔 ¿Es mayor de edad?:", p1.esMayorDeEdad())
# Crear objeto con valores iniciales
# Nota: Recuerda que la observación pide utilizar tus propios datos reales al ejecutar.
p2 = Persona("Mateito", 17, "9876543210101")
p2.mostrar()
print(Fore.YELLOW + " 🤔 ¿Es mayor de edad?:", p2.esMayorDeEdad())