# Exemplo de uso do while
numero_sorteado = 10
numero_escolhido = int(input("Escolha um número entre 1 e 20: "))
while numero_sorteado != numero_escolhido:
    print("Que pena! Tente novamente.")
    numero_escolhido = int(input("Escolha um número entre 1 e 20: "))

print("Parabéns! Você acertou o número.")

#Estrutura com contador

contador = 0
while contador < 5:
    print(contador)
    contador += 1
print('Acabou!')