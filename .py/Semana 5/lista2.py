import mat as mt
import matplotlib.pyplot as plt
import numpy as np

def Q2():
    Matriz = np.array([[1.0000, 0.3808], [2.0000, 4.5265], [3.0000, 5.0574], [4.0000, 8.8480], [5.0000, 9.2784], [6.0000, 10.1501], [7.0000, 11.2439], [8.0000, 13.3886], [9.0000, 12.1952], [10.0000, 14.5999]]) 
    plt.scatter(Matriz[:,0],Matriz[:,1],  marker = 'o', color = 'blue')
    plt.show()
    
    #polinomio
    X= np.log(Matriz[:,0])
    coef = mt.Regressao_linear(X ,Matriz[:,1], 1)    
    Y = coef[1]*np.log(Matriz[:,0]) + coef[0]
    
    plt.plot(Matriz[:,0], Y, '-', color = 'blue')
    plt.scatter(Matriz[:,0],Matriz[:,1],  marker = 'o', color = 'blue')
    plt.show()
    
    Y2 = Matriz[:,1] - Y
    plt.scatter(Matriz[:,0], Y2, marker='x', color= 'Black')
    plt.show()
    print(coef)
    

def Q3():
    dados = np.loadtxt("/home/frog/programacao/python/Semana 5/temperaturaPTC.dat")
    t = dados[0,:]
    R = dados[1,:]
    plt.scatter(t, R, color='Blue', marker='o')
    plt.show()
    
    Yln = np.log(R)
    coef = mt.Regressao_linear(t, Yln, 1)
    A = np.exp(coef[0])
    Yfuncao = A*np.exp(2*coef[1]*t)
    
    plt.scatter(t, R, color='Blue', marker='o')
    plt.plot(t, Yfuncao, '-', color='black')
    plt.show()
    print(A, coef[1])
    print(A*np.exp(2*coef[1]*200))

def Q33():
    pol = np.array([20, 0, 1, 3, -4])
    x = np.linspace(-20, 20, 100)
    y = pol[4]*(x**4) + pol[3]*(x**3) + pol[2]*(x**2) + pol[1]* x + pol[0]
    plt.plot(x, y, '-', color='Blue')
    plt.show()

    pol2 = np.polyfit(x, y, 3)
    y2 = np.polyval(pol2, x)
    plt.plot(x, y2, '-', color='Blue')
    plt.show()

    pol3 = np.polyfit(x, y, 3)
    y3 = np.polyval(pol3, x)
    plt.plot(x, y3, '-', color='Blue')
    plt.show()

Q33()