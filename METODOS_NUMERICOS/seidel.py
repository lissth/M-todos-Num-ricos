#GARCIA HERNANDEZ KARLA LISSETH  2021302472   4RM1

import numpy as np
# INGRESO
A = np.array([[-4, -1, -1],
              [-2,  6  , 1],
              [-1, 1, 7 ]])

B = np.array([3,9,-6])

x0  = np.array([0.,0.,0.])

tolerancia = 0.00001
iteramax = 100

# GAUSS-SEIDEL
tama = np.shape(A)
n = tama[0]
m = tama[1]
#  valores iniciales
x = np.copy(x0)
diferencia = np.ones(n, dtype=float)
errortol = 2*tolerancia

itera = 0
while not(errortol<=tolerancia or itera>iteramax):
    # por fila
    for i in range(0,n,1):
        # por columna
        suma = 0 
        for j in range(0,m,1):
            # excepto diagonal de A
            if (i!=j): 
                suma = suma-A[i,j]*x[j]
        
        nuevo = (B[i]+suma)/A[i,i]
        diferencia[i] = np.abs(nuevo-x[i])
        x[i] = nuevo
    errortol = np.max(diferencia)
    itera = itera + 1

# Respuesta x en columna
x = np.transpose([x])

# NO converge
if (itera>iteramax):
    x=0
# verificar respuesta
verifica = np.dot(A,x)

# resultado
print('respuesta x: ')
print(x)
print('verificar A.x=B: ')
print(verifica)