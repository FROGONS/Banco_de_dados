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
    x = inicial_x[inicial_x != 0]
    y = 1/x
    plt.plot(x, y, '-', color='Black')
    plt.scatter(x, y, color='blue', marker='o', s=10)
    plt.show()

grafico3()