#GARCIA HERNANDEZ KARLA LISSETH  2021302472   4RM1

import numpy as np

# Entrada
A = np.array([[4,2,5],[2,5,8],[5,4,3]])
B = np.array([[60.70],[92.90],[56.30]])
err = 1e-15 

A = np.array(A,dtype=float) 
AB = np.concatenate((A,B),axis=1)
AB0 = np.copy(AB)
mxn = np.shape(AB)
n = mxn[0]
m = mxn[1]

for i in range(0,n-1,1): #iteracion por filas
    columna = abs(AB[i:,i])
    max = np.argmax(columna)
    if (max !=0):
        temp = np.copy(AB[i,:])
        AB[i,:] = AB[max+i,:]
        AB[max+i,:] = temp
AB1 = np.copy(AB)
for i in range(0,n-1,1):
    pivote = AB[i,i]
    adelante = i + 1
    for k in range(adelante,n,1):
        factor = AB[k,i]/pivote
        AB[k,:] = AB[k,:] - AB[i,:]*factor
AB2 = np.copy(AB)

# elimina hacia atras
ultfila = n-1
ultcolumna = m-1
for i in range(ultfila,0-1,-1):
    pivote = AB[i,i]
    atras = i-1 
    for k in range(atras,0-1,-1):
        factor = AB[k,i]/pivote
        AB[k,:] = AB[k,:] - AB[i,:]*factor
    # diagonal a unos
    AB[i,:] = AB[i,:]/AB[i,i]
X = np.copy(AB[:,ultcolumna])
X = np.transpose([X])


# SALIDA
print('Matriz aumentada:')
print(AB0)
print('Pivoteo parcial por filas')
print(AB1)
print('eliminacion hacia adelante')
print(AB2)
print('eliminación hacia atrás')
print(AB)
print('solución de X: ')
print(X)