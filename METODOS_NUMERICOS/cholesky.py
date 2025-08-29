#GARCIA HERNANDEZ KARLA LISSETH  2021302472   4RM1
from math import *
from pprint import pprint


def chol(A):
    n = len(A)
    L = [[0 for x in range(n)] for x in range(n)]
    U = [[0 for x in range(n)] for x in range(n)]
    L[0][0] = 1
    U[0][0] = A[0][0]
    if abs(L[0][0]*U[0][0]) <= 1e-15:
        print("No se puede hacer la descomposición")
        return None
    for j in range(1, n):
        U[0][j] = A[0][j]/L[0][0]
        L[j][0] = A[j][0]/U[0][0]
    for i in range(1, n-1):
        L[i][i] = 1
        s = sum([L[i][k]*U[k][i] for k in range(i)])
        U[i][i] = A[i][i] - s
        if abs(L[i][i]*U[i][i]) <= 1e-15:
            print("No se puede hacer la descomposición")
            return None
        for j in range(i+1, n):
            s1 = sum([L[i][k]*U[k][j] for k in range(i)])
            s2 = sum([L[j][k]*U[k][i] for k in range(i)])
            U[i][j] = A[i][j] - s1
            L[j][i] = (A[j][i] - s2)/U[i][i]
    L[n-1][n-1] = 1.0
    s3 = sum([L[n-1][k]*U[k][n-1] for k in range(n)])
    U[n-1][n-1] = A[n-1][n-1] - s3
    if abs(L[n-1][n-1]*U[n-1][n-1]) <= 1e-15:
        print("No se puede hacer la descomposición")
        return None
    print("Matriz L:")
    pprint(L)
    print("Matriz U:")
    pprint(U)
    return L, U

A = [[4, 3], [6, 3]]
print("Matriz A:")
pprint(A)
chol(A)

A = [[0, 1], [1, 1]]
print("Matriz A:")
pprint(A)
chol(A)

