#Dicionarios

#Criando Dicionarios
dicionario = {}
dicionario2 = dict() #usando a função dict() vazio
dicionario3 = {'nome': 'João', 'idade': 25, 'cidade': 'São Paulo'}
print(dicionario3)  

print(dicionario3['nome'])  # Acessando valor pela chave

#Adicionando elementos
dicionario3['profissão'] = 'Engenheiro'

dicionario3['idade'] = 33  # Atualizando valor existente

#Iterando sobre dicionarios
for chave in dicionario3:
    print(chave, dicionario3[chave])  # Imprime as chaves

print('peso' in dicionario3)  # Verifica se a chave 'peso' existe
