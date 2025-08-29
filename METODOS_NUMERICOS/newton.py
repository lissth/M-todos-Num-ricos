#GARCIA HERNANDEZ KARLA LISSETH  2021302472   4RM1
from math import *

def trig(x):
    return cos(x) - x  # Función 1

def trigprima(x):
    return -sin(x) - 1 #Derivada de la función 1

#Método Newton Raphson
def newton(f, derif, pi, tol, n):
    i = 1
    while i <= n:
        p = pi - f(pi)/derif(pi)
        print("Iter = {0:<2}, p = {1:.12f}".format(i, p))
        if abs(p - pi) < tol:
            return p
        pi = p
        i += 1
    print("Fin de las iteraciones")
    return None
# Datos a evaluar de la primera función
print("Newton función trig(x):")
newton(trig, trigprima, pi/4, 1e-8, 25)

