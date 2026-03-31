#Faça um script Python para ler um inteiro e dizer se ele é par ou ímpar.
def Q1():
    num = int(input('>'))
    if(num % 2 == 0):
        print("par")
    else:
        print("impar")

#Faça um script Python para ler um inteiro e dizer se é positivo,negativo ou zero.
def Q2():  
    num = int(input('>'))
    if(num > 0):
        print(">0")
    elif(num<0):
        print("<0")
    else:
        print(0)

#Faça um script Python para ler dois inteiros, x e y e dizer se o primeiro é divisível pelo segundo.
def Q3():
    x = int(input('>'))
    y = int(input('>'))
    if(x%y == 0):
        print("x é multiplo de y")
    else:
        print("x é nao multiplo de y")

#Faça um script Python para ler dois inteiros, x e y e dizer se o segundo é múltiplo do primeiro.        
def Q4():
    x = int(input('>'))
    y = int(input('>'))
    if(y%x == 0):
        print("x é multiplo de y")
    else:
        print("x é nao multiplo de y")

#aça um script Python para ler 4 números inteiros e mostrar o maior e o menor dentre eles.
def Q5():
    num1 = int(input('>'))
    num2 = int(input('>'))
    num3 = int(input('>'))
    num4 = int(input('>'))
    maior = num1
    if(maior < num2):
        maior = num2
    if(maior < num3):
        maior = num3
    if(maior < num4):
        maior = num4

#Faça um script Python para ler três inteiros e mostrar se eles podem formar um triângulo.
def Q6():
    lado1 = int(input('>'))
    lado2 = int(input('>'))
    lado3 = int(input('>'))
    if(lado1 + lado2 > lado3 and lado2 + lado3 >lado1 and lado3 + lado1> lado2 ):
        print("é possivel fazer um triangulo")
    else:
        print("nao é possivel fazer um triangulo")

#Faça uma script Python para calcular as raízes de uma equação do segundo grau. O script deve ler os
#coeficientes a,b,c da equação ax2 +bx+c = 0, calcular x1 e x2 e mostrar o resultado se as raizes forem
#reais. Se forem complexas deve dize que não há raizes reais.
def Q7():
    a= int(input('digite o a>'))
    b= int(input('digite o b>'))
    c= int(input('digite o c>'))
    if(((b/2)**2) < a*c):
        print("a funcao nao possui raiz real")
    else:
        delta = (b**2) - (4*a*c)
        x1 = (-b + (delta ** 0.5))/2*a
        x2 = (-b - (delta ** 0.5))/2*a
        print("x1 = %d x2 = %d" (x1,x2))
#Fazer um script Python que leia um número entre 0 e 100 que corresponde a uma nota final. O programa
#deve imprimir o conceito do aluno, que vai de A até F
def Q8():
    nota = int(input('digite sua nota >'))
    if(nota <= 100 and nota >= 90):
        print("a")
    elif(nota < 90 and nota >= 80):
        print("b")
    elif(nota < 80 and nota >= 70):
        print("c")
    elif(nota < 70 and nota >= 60):
        print("d")
    elif(nota < 60):
        print(" E (reprovado) ")
    else:
        print("valor invalido")

#Faça um script com o a estrutura if-else do item anterior e teste os valores pedidos.
def Q13():
    x = int(input('>'))
    if(0<x<10):
        y = 4*x
    elif(10<x<40):
        y = 10*x
    else:
        y= 500
    print(y)
    
#Escreva um script para efetuar o cálculo dado abaixo:
#h(T) = T - 10 quando 0 < T < 100
#h(T) =  0.45 T + 900 quando T > 100
def Q14():
    T = int(input('digite T >'))
    if(0<T<100):
        y = T-10
    elif(T>100):
        y = 0.45 * T + 900
    print(y)

#Faça um script para calcular a função f (x) dada. Experimente diferentes valores de x.
#f(x) = -1 if x < 0
#= 0 if x = 0
#= 1 if x > 0
def Q15():
    x = float(input('digite x >'))
    if(x == 0):
        print(0)
        return
    
    y = abs(x)/x
    print(y)

#Faça um script para ler um número inteiro, entre 1 e 7, relacionados com os dias da semana, 1 = domingo,
#2 =segunda-feira, etc. De acordo com o valor lido, o script deve informar o dia da semana.
def Q16():
    dias_da_semana = {2 : "segunda",  3 : "terça", 4: "quarta", 5 : "quinta", 6 : "sexta", 7 : "sabado", 1 : "segunda"}
    dia = int(input('digite um numero [0,7] :'))
    if(1<=dia<=7):
        print(dias_da_semana[dia])
    else:
        print("valor invalido")

def main():
    menu = 0
  
    print("sair - 0")
    print("Q-1")
    print("Q-2")
    print("Q-3")
    print("Q-4")
    print("Q-5")
    print("Q-6")
    print("Q-7")
    print("Q-8")
    print("Q-13")
    print("Q-14")
    print("Q-15")
    print("Q-16")
    
    menu = int(input('>'))
    if(menu == 1):
        Q1()
    elif(menu == 2):
        Q2()
    elif(menu == 3):
        Q3()
    elif(menu == 4):
        Q4()
    elif (menu == 5):
        Q5()
    elif(menu == 6):
        Q6()
    elif(menu == 7):
        Q7()
    elif(menu == 8):
        Q8()
    elif(menu == 13):
        Q13()
    elif (menu == 14):
        Q14()
    elif(menu == 15):
        Q15()
    elif(menu == 16):
        Q16()
    else:
        print("valor invalido")
main()