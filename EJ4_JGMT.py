# Jonathan Gabriel Morales Torres
# POO en Python
# Nombre de colores
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("Jonathan M.")
print(Fore.LIGHTBLACK_EX + titulo + Style.RESET_ALL)
# Clase de fábrica
class Fabrica():
    def _init_(self, llantas, color, precio):
        # Valores iniciales
        self._llantas=llantas
        self.color=color
        self._precio=precio
# Clase de moto
class Moto(Fabrica):
    def cantidad(self):
        print("La cantidad de llantas: {}nEl color es: {}nEl precio es: {}". format(self._llantas,self.color, self._precio))
        print("OBJETO=moto")
# Clase de carro
class Carro(Fabrica):
    def cantidad(self):
        print("La cantidad de llantas: {}nEl color es: {}nEl precio es: {}". format(self._llantas,self.color, self._precio))
        print("OBJETO=carro")
        # imprimimor objeto

# Objeto 1
moto=Moto(2, "Gris", "Q200")
moto.cantidad()
# Objeto 2
carro=Carro(4 ,"Negro", "Q600")
carro.cantidad()