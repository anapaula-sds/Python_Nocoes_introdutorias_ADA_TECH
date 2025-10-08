'''#antes

nota1 = 7.0
nota2 = 8.5
nota3 = 6.0

#com lists
notas = [7.0, 8.5, 6.0]

#criando listas
lista = []
lista = list()
lista = [28, 'Ana', 3.14, False]
lista_de_lista = [10[1, 2, 3]]

#indexação e slices (fatiamento)
lista = [28, 'Ana', 3.14, True]
print(lista[0]) #28
print(lista[1]) #'Ana'
print(lista[1:3]) #['Ana', 3.14]

#slices (fatiamento)
lista = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(lista[2:5]) #[2, 3, 4]
print(lista[:3]) #[0, 1, 2]
print(lista[7:]) #[7, 8, 9]
print(lista[::2]) #[0, 2, 4, 6,]

for elemento in lista:
    print(elemento)

print(len(lista)) #10

for i in range(len(lista)):
    print(lista[i])'''

#MEtodos de listas

lista = [1, 3, 12, 8, 2]

print ('Antes do append', lista)

#Append

lista.append(3) #adiciona um elemento ao final da lista
print('Depois do append', lista)

#Insert

lista.insert(2, 10)  #(indice, valor)

#extend
lista2 = [1, 2, 3]
lista.extend(lista2) #adiciona elementos da lista 2 no final da lista
print('Depois do extend', lista)    

#pop
lista.pop() #remove o ultimo elemento da lista
print('Depois do pop', lista)

lista.pop(0) #remove o elemento do indice 0
print('Depois do pop 0', lista)

#Remove
lista.remove(3) #remove o primeiro valor igual a 3
print('Depois do remove', lista)

#count
print('Quantidade de 2 na lista', lista.count(2)) #quantidade de vezes

#Index
print('Indice do valor 12', lista.index(12)) #indice do valor 12

#Sort
lista.sort() #ordena a lista de forma crescente
print('Depois do sort', lista)  
lista.sort(reverse=True) #ordena a lista de forma decrescente
print('Depois do sort reverso', lista)

            #FUNÇÕES

#Função len
print('Tamanho da lista', len(lista)) #tamanho da lista

#Função sum
print('Soma dos elementos da lista', sum(lista)) #soma dos elementos da lista

#Função max
print('Maior elemento da lista', max(lista)) #maior elemento da lista

#Função min
print('Menor elemento da lista', min(lista)) #menor elemento da lista
