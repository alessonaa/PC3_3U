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

class Universidad:
    def __init__(self, Nombre):
        self.Nombre = Nombre

# Clase Carrera (especialidad del estudiante)
class Carrera:
    def carrera(self, especialidad):
        self.especialidad = especialidad

# Clase Estudiante que hereda de Universidad y Carrera
class Estudiante(Universidad, Carrera):
    def datos(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        # Imprimir los datos completos del estudiante
        print(Fore.LIGHTBLUE_EX + f" El nombre del estudiante es {self.nombre} 🌸, " +
              f"tiene {self.edad} años 🍥, "
              + f" \n su especialidad es {self.especialidad}. "
              + f" \n Estudia en la Universidad {self.Nombre}.")

# Crear objeto Estudiante
persona = Estudiante("Harvard 👩‍🎓")
# Asignar la especialidad
persona.carrera("Ingeniería Mecatrónica 🧰")
# Asignar nombre y edad, e imprimir
persona.datos("Alessandra", 16 )