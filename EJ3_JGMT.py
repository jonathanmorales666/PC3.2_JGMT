# Jonathan Gabriel Morales Torres
# POO en Python
# Nombre de colores
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("Jonathan M.")
print(Fore.LIGHTBLACK_EX + titulo + Style.RESET_ALL)
# Clase eprsona
class Persona():
    # Valores iniciales
    def __init__(self, nom, ape):
        self.nombre = nom
        self.apellido = ape
    # Método de nombre completo
    def nombre_completo(self):
        print(self.nombre + " " + self.apellido)
# Clase de estudiante
class Estudiante(Persona):
    # Valores inicales
    def __init__(self, nom, ape, carr):
        super().__init__(nom,ape)
        self.carrera = carr
    # Método de mostrar carrera
    def mostrar_carrera(self):
        print(self.carrera)