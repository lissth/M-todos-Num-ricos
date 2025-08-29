#GARCIA HERNANDEZ KARLA LISSETH  2021302472   4RM1
from math import *
from pprint import pprint

def distinf(x, y):
    return n([abs(x[i] - y[i]) for i in range(len(x))])

def Jacobi(A, b, x0, err, n):
    n = len(A)
    x = [0.0 for x in range(n)]
    k = 1
    while k <= n:
        for i in range(n):
            if abs(A[i][i]) <= 1e-15:
                print("Imposible iterar")
                return None
            s = sum([A[i][j]*x0[j] for j in range(n) if j != i])
            x[i] = (b[i] - s)/A[i][i]
        pprint(x)
        if distinf(x, x0) < err:
            print(r"Solución encontrada")
            return x
        k += 1
        for i in range(n):
            x0[i] = x[i]
    print("Iteraciones agotadas")
    return None

A = [[10, -1, 2], [-1, 11, -1], [2, -1, 10]] #creacion de la matriz
b = [6, 25, -11] #creacion del vector
x0 = [0, 0, 0]  #aproximacion inicial
print("Matriz A:")
pprint(A)
print("Vector b:")
pprint(b)
print("x0:")
pprint(x0)
print("Iteración de Jacobi")