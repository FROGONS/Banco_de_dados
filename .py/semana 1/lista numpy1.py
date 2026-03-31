import numpy as np
import matplotlib . pyplot as plt
def grafico1():
    plt.title('y = x^2')
    x =  np.array(np.arange(-20.,21.))
    y = x**2
    plt.plot(x, y, '-', color='Black')
    plt.show()

def grafico2():
    plt.title('y = x^3')
    x =  np.array(np.arange(-20.,21.))
    y = x**3
    plt.plot(x, y, '-', color='Black')
    plt.scatter(x, y, color='blue', marker='o', s=10)
    plt.show()

def grafico3():
    plt.title('y = 1/x')
    inicial_x =  np.array(np.arange(-20.,21.))
    x = inicial_x[(inicial_x != 0) & (inicial_x !=1)]
    y = 1/x
    plt.scatter(x, y, color='blue', marker='o', s=10)
    plt.show()

def grafico4():
    x_inicial =  np.array(np.arange(-20.,21.))
    x = x_inicial[x_inicial !=2]
    y = (x-1)/(x-2)
    plt.scatter(x, y, color = 'green', marker= 'o', s= 10)
    plt.plot(x, y, '-', color='Blue')
    plt.show()

def graficoSen():

    x = np.arange(0, 2*np.pi, 0.1)
    y = np.sin(x)
    plt.scatter(x, y, color = 'green', marker= 'o', s= 10)
    plt.plot(x, y, '-', color='Blue')
    plt.show()

def graficoCos():

    x = np.arange(0, 4*np.pi, 0.1)
    y = np.cos(x)
    plt.scatter(x, y, color = 'green', marker= 'o', s= 10)
    plt.plot(x, y, '-', color='Blue')
    plt.show()

def main():
    menu = 1
    while( menu != 0):
        print("digite 0 para sair")
        menu = int(input('digite a questao [1:6]>'))

        if(menu == 1):
            grafico1()
        elif(menu == 2):
            grafico2()
        elif(menu == 3):
            grafico3()
        elif(menu == 4):
            grafico4()
        elif(menu == 5):
            graficoSen()
        elif(menu == 6):
            graficoCos()

main()