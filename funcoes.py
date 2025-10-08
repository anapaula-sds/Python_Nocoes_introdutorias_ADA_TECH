'''
print() #imprime uma mensagem na tela(int, float, str) no console (terminal cmd)
input() #recebe uma entrada do usuario (teclado)
len() #retorna o tamanho (quantidade de elementos) de uma lista
max() #retorna o maior valor de uma lista
min() #retorna o menor valor de uma lista
'''

#Função Inicial
def saudacao():
    print('Olá, seja bem vindo!')   
    print('Espero que você aproveite o curso!')

saudacao() #chamada da função

#Função com Parâmetros
def saudacao2(nome, curso):
    print(f'Olá, {nome}, seja bem vindo!')   
    print(f'Espero que você aproveite o curso de, {curso}!')

saudacao2('Ana', 'Python') #chamada da função com argumento
saudacao2('João', 'Javascript') #chamada da função com argumento

#Função com parâmetros default
def saudacao3(nome='Usuário', curso='Python'):
    print(f'Olá, {nome}, seja bem vindo!')   
    print(f'Espero que você aproveite o curso de, {curso}!')
saudacao3() #chamada da função com argumento default

#Função com retorno
def soma(a, b):
    return a + b
resultado = soma(2, 3) #chamada da função com argumento
print('O resultado da soma é:', resultado)

def calculadora(num1, num2, operacao='+'):
    if operacao == '+':
        return num1 + num2
    elif operacao == '-':
        return num1 - num2
    elif operacao == '*':
        return num1 * num2
    elif operacao == '/':
        return num1 / num2
    else:
        return 'Operação inválida'  

print(calculadora(10, 5)) #chamada da função com argumento
print(calculadora(10, 5, '-')) #chamada da função com argumento
print(calculadora(10, 5, '*')) #chamada da função com argumento
print(calculadora(10, 5, '/')) #chamada da função com argumento
