# ------------------------------------------
#            A L E S S A N D R A
# ------------------------------------------

import pyfiglet
from colorama import init, Fore, Back, Style
init()
from rich.console import Console
console = Console()
titulo = pyfiglet.figlet_format("- A l e s s i t a - ")
print(Fore.LIGHTCYAN_EX + titulo + Style.RESET_ALL)

# c l a s e     b a s e     a n i m a l
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre  # nombre del animal
    # instanciamos el metodo de nuestra clase
    def sonido (self):
        pass # Metodo que sera sobrescrito por las clases hijas
    # instanciamos el segundo metodo de nuestra clase
    def descripcion(self):
        return f"Soy un animal llamado {self.nombre}"

# c l a s e     h i j a     p e r r o
class Perro(Animal):
    def __init__(self, nombre, raza):
        super().__init__(nombre) # llamamos al constructor de nuestra clase base
        self.raza = raza # atributo propio del perro
    # m e t o d o s     h e r e d a d o s
    # instanciamos el metodo sonido
    def sonido(self):
        return "Guau Guau 🐶"  # Sonido del perro
    # instanciamos el metodo descripcion
    def descripcion(self):
        return Fore.RESET + f"Soy un perro llamado {self.nombre}, de raza {self.raza} 🦴"

# c l a s e     h i j a     g a t o
class Gato(Animal):
    def __init__(self, nombre, color):
        super().__init__(nombre) # llamamos al constructor de nuestra clase base
        self.color = color # atributo propio del gato
    # m e t o d o s     h e r e d a d o s
    # instanciamos el metodo sonido
    def sonido(self):
        return "Miau Miau 😸"  # Sonido del perro
    # instanciamos el metodo descripcion
    def descripcion(self):
        return Fore.RESET + f"Soy un perro llamado {self.nombre}, de color {self.color} 🐈‍⬛"

# f u n c i o n     p r u e b a     c l a s e s
def probar_animal(animal):
    print(animal.descripcion())
    print(" Sonido: ", animal.sonido())
