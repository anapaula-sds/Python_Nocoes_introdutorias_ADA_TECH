#Estruturas Condicionais

idade = int(input('Digite sua idade: '))

if idade >= 18:
    print('Você é maior de idade.')
else:
    print('Você é menor de idade.')


#Estrutura condicional com elif 

media = float(input('Digite sua media: '))

if media >= 7:
    print('Aprovado')
elif media >= 5:
    print('Recuperação')
else:
    print('Reprovado')


median = 10
presenca = 100

if median >= 7 and presenca >=70:
    print('Aprovado')
else:
    print('Reprovado')