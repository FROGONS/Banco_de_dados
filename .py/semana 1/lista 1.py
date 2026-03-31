def exercicio1():
    print("teste")

def exercicio2():
    pessoa = {input('digite sua idade: ') : input('digite seu nome: ')}
    print("sua idade e nome são: %s" % pessoa)

def exercicio4():
    media = 0
    for i in range(0,5):
        numeros = float(input('digite um numero: '))
        media += numeros
    print("a soma é igua a: ", media)
    media /= 5
    print("a média é igual a: ", media)

def exercicio3():
    print("digite um numero a cada '>' ")
    numeros = [int(input('>')), int(input('>')), int(input('>'))]
    print(numeros)
    soma = numeros[0] + numeros[1] + numeros[2]
    print("a soma desses numeros é: ", soma)
    produto = numeros[0] * numeros[1] * numeros[2]
    print("o produto é: ", produto)


def menu():
    print("sair - 0")
    print("lista 1- 1")
    print("lista 2- 2")
    print("lista 3- 3")
    menu = int(input('>'))
    match menu:
        case 0:
            return
        case 1:
            print("sair - 0")
            print("Q1 - 1")
            print("Q2 - 2")
            print("Q3 - 3")
            print("Q4 - 4")
            
            questao = int(input('digite o numero da quetão: '))
            match questao:
                case 1:
                    exercicio1()
                case 2:
                    exercicio2()
                case 3:
                    exercicio3()
                case 0:
                    return
menu()    