# Jonathan Gabriel Morales Torres
# Ejercicios de operaciones
# nOMBRE DE COLORES
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("Jonathan M.")
print(Fore.LIGHTBLACK_EX + titulo + Style.RESET_ALL)
# Clase calculadora
class Calculadora():
    def _init_(self, num1, num2):
       self._num1=num1
       self._num2=num2
# método de suma
def suma(self):
    resultado=self._num1 + self._num2
    print(f"El resultado de la suma es: {self._num1} + {self._num2}={resultado}")
# Método de resta
def resta(self):
    resultado=self._num1 - self._num2
    print(f"El resultado de la resta es: {self._num1} - {self._num2}={resultado}")
# Método de división
def division(self):
    resultado=self._num1 // self._num2
    print(f"El resultado de la divison es: {self._num1} // {self._num2}= {resultado}")
# Método de multiplicación
def multiplicacion(self):
    resultado=self._num1 * self._num2
    print(f"El resultado de la multiplicacion es: {self._num1} * {self._num2} = {resultado}")
# Opera #1
operacion=Calculadora(10, 5)
operacion.suma()
# Opera #2
operacion=Calculadora(20, 5)
operacion.resta()
# Opera #3
operacion=Calculadora(15, 3)
operacion.division()
# Opera #4
operacion.multiplicacion()