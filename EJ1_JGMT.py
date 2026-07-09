# Jonathan Gabriel Morales Torres
# Ejercicio de aprobaod y no

# Implementamos nombre
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("Jonathan M.")
print(Fore.LIGHTBLACK_EX + titulo + Style.RESET_ALL)
#Creamos clase estudiante
class Estudiante():
    #definimos los parametros
    def _init_ (self , nombre , nota):
      self.nombre=nombre
      self.nota=nota
    #método de imprimir
    def imprimir(self):
     print(f"Nombre: {self.nombre} nNota: {self.nota}")
    # método de resultados
    def resultados(self):
       if self.nota >= 7:
          print("Has APROBADO!")
       else:
        print("Has REPROBADO!")

estudiante1=Estudiante("Pedro" , 5 )
estudiante1.imprimir()
estudiante1.resultados()

estudiante2=Estudiante("Elizabeth" , 7 )
estudiante2.imprimir()
estudiante2.resultados()