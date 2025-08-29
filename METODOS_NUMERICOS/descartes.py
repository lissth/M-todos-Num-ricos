#GARCIA HERNANDEZ KARLA LISSETH  2021302472   4RM1
#REGLA DE LOS SIGNOS DE DESCARTES

n= int(input("GRADO DEL POLINOMIO:"))
nc=n+1
px=[]
pxn=[]
rrp=[]
rrn=[]
print("Coeficientes del grado 0 al n")

for i in range(nc):
    a=input()
    px.append(int(a))

pxn.append(px[0])
for i in range(nc):
    if i+1<nc:
        b=(px[i+1])*(pow(-1,i+1))
        pxn.append(b)
print(pxn)

sp=0
c=0
for i in range(nc):
    if i+1<nc:
        if px[i]>=0 and px[i+1]<0:
            c=1
        elif px[i]<0 and px[i+1]>=0:
            c=1
        else:
            c=0
        sp=sp+c
print("Cambios de signo en p(x):",sp)

sn=0
for i in range(nc):
    if i+1<nc:
        if px[i]>=0 and px[i+1]<0:
            c=1
        elif px[i]<0 and px[i+1]>=0:
            c=1
        else:
            c=0
        sn=sn+c
print("Cambios de signo en p(-x):",sn)

rrp.append(sp)
rrn.append(sn)

while sp>1:
    sp=sp-2
    rrp.append(sp)
print("Posibles raices reales positivas:",rrp)

while sn>1:
    sn=sn-2
    rrn.append(sn)
print("Posibles raices reales negativas:",rrn)

com=len(rrp)*len(rrn)
print(com)

ri=[]
for i in rrp:
    for j in rrn:
        im=n-(i+j)
        ri.append(im)
print(ri)

nueva=[]
reservada=[]
contador=0
for e in range(len(rrp)):
    for k in range(len(rrn)):
        reservada.append(rrp[e])
        reservada.append(rrn[k])
        reservada.append(ri[contador])
        nueva.append(reservada)
        reservada=[]
        contador+1
print(nueva)
print()
print(reservada)