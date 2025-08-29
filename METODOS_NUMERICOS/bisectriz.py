#GARCIA HERNANDEZ KARLA LISSETH  2021302472   4RM1
from math import *

def biseccion(funcion, a, b, error):
       i=1
       while i <= 1000:
               salto = a+(b-a)/2
               print("iter = {0:<3}, a = {1:.10f}, b = {2:.10f}".format(i,a,b))
               if (b-a)/2 < error:
                return salto
               i+=1
               if funcion(a)*funcion(salto)>0:
                   a=salto
               else:
                   b=salto
def f(x):
    return x*sin(x)-1

biseccion(f,1,2,1e-15)
