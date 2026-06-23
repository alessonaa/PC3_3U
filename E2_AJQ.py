# ------------------------------------------
#            A L E S S A N D R A
# ------------------------------------------

import pyfiglet
from colorama import init, Fore, Back, Style
init()
from rich.console import Console
console = Console()
titulo = pyfiglet.figlet_format("- A l e s s i t a - ")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
import math  # Importamos el módulo matemático nativo de Python para usar Pi (math.pi)

# CLASE PADRE (SUPERCLASE)
class Figura(object):
    def __init__(self, nombre):
        # El constructor recibe un nombre y lo asigna como atributo del objeto
        self.nombre = nombre
    def area(self):
        # calcula su área de forma totalmente diferente.
        pass
    def perimetro(self):
        # Metodo genérico para el perímetro, también se sobreescribirá en las hijas.
        pass

# C L A S E S   H I J A S
class Rectangulo(Figura):
    def __init__(self, base, altura):
        # type(self).__name__ obtiene automáticamente el texto "Rectangulo" como nombre
        self.nombre = type(self).__name__
        self.base = base  # Guarda el valor de la base pasado al crear el objeto
        self.altura = altura  # Guarda el valor de la altura pasado al crear el objeto
    def area(self):
        # Sobreescribe el mtodo original para aplicar la fórmula: Base * Altura
        return self.base * self.altura
    def perimetro(self):
        # Sobreescribe el metodo original para aplicar la fórmula: 2*Base + 2*Altura
        return 2 * self.base + 2 * self.altura
    def __str__(self):
        # Metodo especial que define cómo se representará el objeto en texto
        # cuando se use un 'print(objeto)'
        return Fore.LIGHTYELLOW_EX + f'{self.nombre}[base:{self.base} altura:{self.altura}]'

class Circulo(Figura):
    def __init__(self, radio):
        # Obtiene automáticamente el texto "Circulo" como nombre
        self.nombre = type(self).__name__
        self.radio = radio  # Guarda el valor del radio pasado al crear el objeto
    def area(self):
        # Aplica la fórmula matemática: Pi * Radio^2
        return math.pi * self.radio * self.radio
    def perimetro(self):
        # Aplica la fórmula del contorno: 2 * Pi * Radio
        return 2 * math.pi * self.radio
    def __str__(self):
        # Define la presentación en texto exclusiva para el Círculo
        return Fore.LIGHTYELLOW_EX + f'{self.nombre}[radio:{self.radio}]'

def probar_figura(figura):
    print(figura)  # Imprime el diseño definido en el __str__ de la figura
    print( Fore.LIGHTCYAN_EX + ' 🌟 Area: ', figura.area())  # Llama al metodo .area() correspondiente del objeto
    print( Fore.LIGHTCYAN_EX + ' 🌟 Perimetro: ', figura.perimetro())  # Llama al metodo .perimetro() correspondiente del objeto