import numpy as np
import matplotlib . pyplot as plt

import numpy as np

def Fix2():
    m = int(input('digite o M >'))
    n = int(input('digite o N >'))
    matriz = np.zeros((m,n))

    for i in range(m):
        for j in range(n):
            if(i<j):
                matriz[i][j] = (i-j)
            else:
                matriz[i][j] = (i+j)
    print(matriz)
Fix2()

#Todos os graficos foram muito parecidos

def Plota_scatter(x : np.array, y : np.array):
    plt.scatter(x,y, color = 'black', marker='.',s=100)
    plt.show()

def Plota_figura(x : np.array, y : np.array, pol1: np.polyfit):
    x_range = np.linspace(min(x), max(x), 100)
    y_range = pol1(x_range)
    plt.plot(x_range, y_range, '-', color='Black')
    plt.scatter(x,y, color='red',marker='.', s=100)
    plt.show()

def PLota_plt(x : np.array, y : np.array):
    plt.plot(x,y,'.',markersize = 10)
    plt.show()

def main():
    x= np.array([28.0, 8.0, 11.0, 37.0, 15.0, 25.0, 51.0, 11.0, 32.0, 34.0, 43.0, 2.0, 40.0, 16.0, 40.0, 25.0, 40.0, 17.0, 21.0, 57.0])
    y= np.array([8.0, 8.0, 9.0, 72.0, 22.0, 51.0, 85.0, 4.0, 75.0, 48.0, 72.0, 1.0, 62.0, 37.0, 75.0, 42.0, 75.0, 47.0, 57.0, 95.0])
    polinomio1 = np.poly1d(np.polyfit(x,y,1))
    polinomio2 = np.poly1d(np.polyfit(x,y,2))
    polinomio3 = np.poly1d(np.polyfit(x,y,3))
    print(polinomio1)
    print(polinomio2)
    print(polinomio3)
    Plota_scatter(x,y)
    PLota_plt(x,y)
    Plota_figura(x, y, polinomio1)
    Plota_figura(x, y, polinomio2)
    Plota_figura(x, y, polinomio3)
main()