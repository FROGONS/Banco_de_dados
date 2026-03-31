import mat as mt
import matplotlib.pyplot as plt
import numpy as np

def Q1():
    matrizXxF = [[14, 0.013], [18, 0.02], [8, 0.009], [9, 0.01], [13, 0.012]]
    print(matrizXxF)
    matrizXxF = np.array(matrizXxF)
    print(matrizXxF)
    plt.scatter(matrizXxF[:,0], matrizXxF[:,1], marker = 'D', color = 'blue')
    plt.show()
    
    #grafico ax + b
    pol1 = mt.Regressao_linear(matrizXxF[:,0],matrizXxF[:,1], 1)
    Y = pol1[1]*matrizXxF[:,0] + pol1[0]
    plt.scatter(matrizXxF[:,0], matrizXxF[:,1], marker = 'D', color = 'blue')
    plt.plot(matrizXxF[:,0], Y,'-', color = 'Black')
    plt.show()    

def Q2():
    #Há erro na matriz FxV nos pares ((1220, 60), (830, 70))
    MatrizFxV = [[25, 10], [70, 20], [380, 30], [550, 40], [610, 50], [1450,80]]
    MatrizFxV = np.array(MatrizFxV)
    plt.scatter(MatrizFxV[:,1], MatrizFxV[:,0], marker= 'o', color = 'black')
    plt.show()
    pol_erro = mt.Regressao_linear(MatrizFxV[:,1], MatrizFxV[:,0], 1)
    print(pol_erro)
    Y= MatrizFxV[:,1]*pol_erro[1] + pol_erro[0]
    plt.scatter(MatrizFxV[:,1], MatrizFxV[:,0], marker = 'o', color = 'blue')
    plt.plot(MatrizFxV[:,1], Y,'-', color = 'Black')
    plt.show()


    
def Q22():
    dados = np.loadtxt("/home/a2024951931/Documentos/py/CrescimentoExponencialJuros.dat")
    X = dados[0,:]
    Y = dados[1,:]
    plt.scatter(X, Y, marker = 'o', color = 'blue')
    plt.show()
    LmY = np.log(Y)
    pol1 = mt.Regressao_linear(X, LmY, 1)
    A = np.exp(pol1[0])
    r = pol1[1]
    Y2 = A*(np.exp(r*X))
    plt.scatter(X, Y, marker = 'o', color = 'blue')
    plt.plot(X, Y2, '-', color = 'Black') 
    plt.show() 
    print(A, r)   
