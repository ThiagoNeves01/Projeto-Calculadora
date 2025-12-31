import os
def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

limpar_tela()
while True:
    escolha = input("""Escolha a operaçao que deseja realizar:

    0: soma
    1: subtracao
    2: multiplicacao
    3: divisao
    4: exponenciacao
    """)
    limpar_tela()

    if escolha == '0':
        print('+ escolhida')
    elif escolha == '1':
        print('- escolhida')
    elif escolha == '2':
        print('* escolhida')
    elif escolha == '3':
        print('/ escolhida')
    elif escolha == '4':
        print('** escolhida')


    n1 = int(input('Qual o primeiro valor: '))
    n2 = int(input('Qual o segundo valor: '))

    if escolha == '0':
        print(f'resultado: {n1 + n2}')
    elif escolha == '1':
        print(f'resultado: {n1 - n2}')
    elif escolha == '2':
        print(f'resultado: {n1 * n2}')
    elif escolha == '3':
        print(f'resultado: {n1 / n2}')
    elif escolha == '4':
        print(f'resultado: {n1 ** n2}')
    
    continuar = input('\nDeseja fazer outra operaçao? s/n').lower()
    if continuar != 's':
        print('Encerrando a calculadora...')
        break
    limpar_tela()