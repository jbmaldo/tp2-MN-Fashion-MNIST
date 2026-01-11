from sklearn.model_selection import train_test_split
from sklearn.preprocessing import normalize
import matplotlib.pyplot as plt
import numpy as np
from statistics import mode


# Traemos los datos
X_train = np.loadtxt("datos/X_train.csv", delimiter=",")
y_train = np.loadtxt("datos/y_train.csv", delimiter=",").astype(int)
X_test = np.loadtxt("datos/X_test.csv", delimiter=",")
y_test = np.loadtxt("datos/y_test.csv", delimiter=",").astype(int)


def calcular_exactitud(k, semilla):	# k = Cantidad de vecinos. El hiperparámetro del clasificador. semilla = random_state con un numero x genera exactamente los mismos cortes. Es una manera que tiene el paquete para poder replicar experimentos. Nos va a servir para el informe. Para más info: https://realpython.com/train-test-split-python-data/
    
    # (a)
    X_newtrain, X_dev, y_newtrain, y_dev = train_test_split(X_train, y_train, test_size=0.2, random_state=semilla, stratify=y_train)
    
    cant_dev = len(y_dev)
    cant_test = len(y_newtrain)
    exactitud = 0
    tipos = np.empty(shape=(cant_dev, cant_test, 2))    # Por el tema de dimensiones tengo que crear esta matriz nueva, no puedo pasar la previa a tuplas porque rompe todo

    # X_newtrain es t x 784 -> Ahora el producto T x D esta definido, y devuelve una matriz que en la columna j tiene las distancias del dato de dev j con cada dato de entrenamiento (fila i)

    # Normalizo cada dato (Ver: https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.normalize.html)
    X_newtrain_n = normalize(X_newtrain)
    x_dev_n = normalize(X_dev) 


    x_dev_n = x_dev_n.T
    distancias = np.ones((cant_test, cant_dev)) - (X_newtrain_n @ x_dev_n)


    distancias = distancias.T   # Para tener en cada fila la cercania del dato de dev iesimo con los t datos de entrenamiento

    for i, e in enumerate(distancias):
        for j, d in enumerate(e):
            tipos[i][j] = [d, y_newtrain[j]]


    
    for i,d in enumerate(tipos):
        d = sorted(d, key=lambda x: x[0])
        corte = d[:k]
        exactitud += (mode([i[1] for i in corte]) == y_dev[i])

    return exactitud/cant_dev
        

        
# PASO 2)
def efectividad_k(k):
    semillas = [10, 1, 3]  # De momento generamos 3 particiones distintas sobre las cuales después vamos a calcular el promedio de efectividad que será la efectividad del k
    resultados = np.empty(len(semillas))

    for i in range(len(semillas)):
        resultados[i] = calcular_exactitud(k, semillas[i])
    
    print(str(k) + ": " + str(np.mean(resultados))) # Para ir viendo en la terminal como quedan.
    return np.mean(resultados)

def optimizar_k(K):
    resultados = np.empty(K)
    for i in range(1, K + 1):
        resultados[i - 1] = efectividad_k(i)

    return np.argmax(resultados) + 1   # Devuelve el indice que corresponde al maximo elemento del array. En caso de empate devuelve el primero. Quizas es de interes devolverlos todos, lo podemos ver mas adelante

print(optimizar_k(10))
