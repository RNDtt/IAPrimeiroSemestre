#Q 1
#Descobrindo valores pares na matriz
matriz = [[1,2,3,4,5],[6,7,8,9,0],[11,12,13,14,15],[16,17,18,19,20],[12,4,2,67,2]]
lista = 0
for i in matriz:
     for k in i :
        if k % 2 == 0:
            lista += 1
print("QUantidade de numeros pares na matriz dada pelo usuario: ")
print(lista)


#Q2
#somando valores das colunas m[0][0]
valorc1 = 0
valorc2 = 0
valorc3 = 0
m = [[1,2,3],[4,5,6],[7,8,9]]
for i in m:
    for k in range(0,3):
        if k == 0:
            valorc1 += i[k]
        elif k == 1:
            valorc2 += i[k]
        elif k == 2:
            valorc3 += i[k]
print(f"{valorc1}\n{valorc2}\n{valorc3}")


#Q3
#Calculo da media dos valores de uma matriz
m = [[1,2,3,4,5],[6,7,8,9,0]]
soma = 0
for i in m:
    for j in i:
        soma += j
r = soma/10
print(r)


#Q4
#Valor maior e menor dentro da matriz
m = [[1,2,4,5,6,7],[123,412,541,5423,0,142],[321,231,123,231,523,8192]]
ia = []
for i in m:
    for j in i:
        ia.append(j)
ia.sort()
minus = ia[0]
plus = ia[-1]
print(f"O menor valor da matriz é igual a: {minus}, já o maior valor é igual a: {plus}")


#Q5
#Inversão de matriz
m = [[1,2,3],[4,5,6],[7,8,9]]
n = [[],[],[]]
for i in m:
    n[0].append(i[0])
for i in m:
    n[1].append(i[1])
for i in m:
    n[2].append(i[2])
for i in n:
    print(i)
print(f"\n\nValores de duas matrizes somados\n")


#Q6
#Soma equivalente de matrizes
m = [[1,2],[2,3],[3,4],[4,5],[5,6]]
n = [[1,2],[3,4],[5,6],[7,8],[9,0]]
mn = [[],[],[],[],[]]
for i in range(len(mn)):
    mn[i].append(m[i][0]+n[i][0])
for i in range(len(mn)):
    mn[i].append(m[i][1]+n[i][1])
for i in range(len(mn)):
    print(f"{mn[i]}")


#Q7
#Soma da diagonal
m = [[1,2,3,4,5]
    ,[6,7,8,9,0]
    ,[11,12,13,14,15]
    ,[16,17,18,19,20]
    ,[12,4,2,67,2]]
a=0
j=0
i=0
for i in m:
    a += i[j]
    j += 1
print(a)
a=0
j=0


#Q8 e Q9
#Triagulo superior e inferior
m = [[1,1,1,1,1]
    ,[0,1,1,1,1]
    ,[0,0,1,1,1]
    ,[0,0,0,1,1]
    ,[0,0,0,0,1]]
         

def e_triangular_superior(m):
    n = len(m)
    for i in range(n):
        for j in range(i):        # j vai de 0 até i-1 (abaixo da diagonal)
            if m[i][j] != 0:
                return False
    return True

# Exemplo
if e_triangular_superior(m)==True:
    print("Triangulo superior")
else:
    print("mentira")

def e_triangular_inferior(matriz):
    n = len(matriz)
    for i in range(n):
        for j in range(i + 1, n):   # j vai de i+1 até n-1 (acima da diagonal)
            if matriz[i][j] != 0:
                return False
    return True

matriz = [
    [1, 0, 0, 0, 0],
    [3, 2, 0, 0, 0],
    [4, 1, 2, 0, 0],
    [5, 5, 2, 4, 0],
    [1, 2, 4, 5, 1]
]

if e_triangular_inferior(matriz)==True:
    print("Triangulo Inferior")
else:
    print("mentira")
