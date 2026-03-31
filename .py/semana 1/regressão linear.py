import numpy as np

def Q1_primeiroGrau(x : np.array, y : np.array):
    x1 = np.sum(x)/len(x)
    y1 = np.sum(y)/len(y)
    Sxy = 0
    Sxx = 0
    for i in range(len(x)):
        Sxy += (x[i] - x1)*(y[i] - y1)
        Sxx += (x[i] - x1)**2

    a = Sxy/Sxx
    b = y1 - a*x1
    print(a, b)


def main():
    x = np.array([1.1412, 2.6141, 3.2459])
    y = np.array([1.3022, 6.833, 10.5361])
    Q1_primeiroGrau(x, y)  
    print(np.polyfit(x, y, 1))

main()