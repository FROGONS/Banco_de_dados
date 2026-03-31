#Faça um script Python para contar o N primeiros números naturais pares, sendo N dado pelo usuário.
def Q1():
    n = int(input('>'))
    for i in range(0, n, 2):
        print(i)
#Faça um Script em Python para ler 6 números inteiros, mostrá-los e mostrar o valor da soma dos números
#pares e dos números ímpares.
def Q2():
    somaPar = 0
    somaImpar = 0

    for i in range(6):
        temp = int(input('>'))
        if (temp % 2 == 0):
            somaPar += temp
        else :
            somaImpar += temp

    print("pares: ", somaPar, " impares: ", somaImpar)

#Fazer um script que calcule e escreva a soma dos N (dado pelo usuário) primeiros termos da série abaixo:
def Q3():
    N = int(input('>'))
    soma = 0
    for i in range(N):
        if( i%2 == 0):
            soma += (480 - 5*i)/(10 + i)
        else:
            soma -=(480 - 5*i)/(10 + i)
    print(soma)

#Faça um script para efetuar o somatório dado na equação 4.1 até que o resultado seja maior ou igual a um
#número N > 0 dado pelo usuário.
def Q4():
    N = int(input('entre com um numero N >'))
    soma = 0
    while (soma <= N):
        for i in range(-5, 5, 1):
            print(i)
            if(i!= -1):
                soma += (i-1)/(i+1)
    print(soma)

#Faça script para gerar um quadrado de lado N , isto é, N linhas, com linhas que vão de N a 1. O valor de
#3 ≤ N ≤ 15 é dado pelo usuário. A figura abaixo mostra o caso de N = 5.
def Q5():
    N = int(input('>'))
    for i in range(N):
        for j in range(N):
            print((N-j), end = " ")
        print()

def Q6():
    N = int(input('>'))
    for i in range((N+1), 0, -1):
        for j in range(i):
            print("*", end= " ")
        print()




def main():
    x = int(input('>'))
    if (x == 1):
        Q1()
    elif (x == 2):
        Q2()
    elif (x == 3):
        Q3()
    elif(x == 4):
        Q4()
    elif(x==5):
        Q5()
    elif(x == 6):
        Q6()
main()