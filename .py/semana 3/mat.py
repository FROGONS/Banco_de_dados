import numpy as np
""" conjunto de funcoes envolvendo matriz """
def multiplica_matriz(matriz_A : np.array, matriz_B : np.array):
    #numero de linhas da mariz A deve ser igual ao numero de colunas da matriz B
    if(len(matriz_A) != len(matriz_B[0]) ):
        return None
    
    #cria a matriz resultante
    matriz_resultante = np.zeros((len(matriz_A), len(matriz_B[0])))

    for i in range(len(matriz_A)):
        for j in range(len(matriz_B[0])):
            elemento = 0
            for k in range(len(matriz_A[0])):
                elemento += matriz_A[i][k] * matriz_B[k][j]
            matriz_resultante[i][j] = elemento 

    return matriz_resultante

def TranspoeMatriz(Matriz : np.array):
    matrizTransposta = np.zeros((len(Matriz[0]), len(Matriz)))
    for i in range(len(Matriz)):
        for j in range(len(Matriz[0])):
            matrizTransposta[j][i] = Matriz[i][j]
    return matrizTransposta

def menor_matriz(matriz, i, j):
    submatriz = np.delete(matriz, i, axis=0)  
    submatriz = np.delete(submatriz, j, axis=1)
    return submatriz

def DeterminanteMatriz(Matriz : np.array):
    if(len(Matriz) == 2):
        Determinante = 0
        Determinante += (Matriz[0][0] * Matriz[1][1]) - (Matriz[0][1] * Matriz[1][0])
        return Determinante
    
    Determinante = 0

    for j in range(len(Matriz)):
        sinal = (-1)**(j)
        #remove a linha 0 e a coluna j
        submatriz = menor_matriz(Matriz, 0, j)
        Determinante += sinal * Matriz[0, j] * DeterminanteMatriz(submatriz)
    return Determinante

def MatrizAdjacente(Matriz : np.array):
    Resultante = np.zeros((len(Matriz),len(Matriz)))
    for i in range(len(Matriz)):
        for j in range(len(Matriz)):
            Resultante[i][j] = ((-1) ** (i+j))* DeterminanteMatriz(menor_matriz(Matriz, i, j))

    return Resultante

def Regressao_linear(X : np.array, Y : np.array, grau : int):
    matrizXT = []
    
    for i in range(grau+1):
        matrizXT.append(X)

    matrizXT = np.array(matrizXT)
    matrizXT = TranspoeMatriz(matrizXT)
    
    for i in range(len(matrizXT)):
        for j in range(len(matrizXT[0])):
            matrizXT[i][j] = matrizXT[i][j]**(j)

    matrizX = matrizXT
    matrizXT = TranspoeMatriz(matrizXT)
    print(matrizX)
    print(matrizXT)
    
    ProdutoXXT = multiplica_matriz(matrizXT, matrizX)
    Determinante = DeterminanteMatriz(ProdutoXXT)
    Adj = MatrizAdjacente(ProdutoXXT)
    Inverso = np.divide(Adj, Determinante)
    ProdutoXTY = np.dot(matrizXT, Y)
    print(ProdutoXTY)
    ProdutoF = np.dot(Inverso, ProdutoXTY)
    
    return ProdutoF