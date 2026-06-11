##Exercicio 1
valores = [1,2,3,3,4124,12,312,312,31,31,312,312,312,3,123,12,3,123,12,31,23,12,312,3,123,12,3,123,12,3,13,12,31,23]
print(f"Soma dos valores {sum(valores)}")
##Exercicio 2
valores = [1,1,1,1,11,1,1,1,1,7,1,1,1,1,1,1]
positivos=0
for i in valores:
    if i >0:
        positivos+=1
print(f"positivos são: {positivos}")
##Exercicio 3
valores = [1,2,3,3,4124,12,312,312,31,31,312,312,312,3,123,12,3,123,12,31,23,12,312,3,123,12,3,123,12,3,13,12,31,23]
e_input = int(input("Digite qual valor deseja conferir: "))
if e_input in valores:
    print("Valor ESTA presente na array")
else:
    print("Numero nao existe na array")
##Exercicio 4
vetor_a = [1,2,3,4,5,6,7,8,9,0]
vetor_b = [1,2,3,4,5,6,7,8,9,0]
vetor_c = []
for i in range(0,len(vetor_a)):
    vetor_c.append(vetor_a[i]+vetor_b[i])
print(vetor_c)
##Exercicio 5 
pares = 0
impares = 0
maior50=0
menor7=0

for i in valores:
    if i % 2 == 0:
        pares+=1
    if i % 2 == 1:
        impares+=1
    if i> 50:
        maior50+=1
    if i < 7:
        menor7+=1
print(f"\nValores Pares: total - {pares}\nValores Impares: total - {impares}\nValores maiores que 50: total - {maior50}\nValores menores que 7: total - {menor7}")