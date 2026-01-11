import numpy as np

def criterio_de_parada(v, v_ant, eps):
  cos_angle = np.dot(v, v_ant)
  return (1-eps) <  (cos_angle) <= 1

def power_iteration(A, niter=10000, eps=1e-6):
    """
    Calcula el autovector al autovalor asociado de valor máximo

    Devuelve (a, v) con a autovalor, y v autovector de A

    Arguments:
    ----------

    A: np.array
        Matriz de la cual quiero calcular el autovector y autovalor

    niter: int (> 0)
        Cantidad de iteraciones

    eps: Epsilon
        Tolerancia utilizada en el criterio de parada
    """

    a:np.double = 1
    
    v = np.random.randint(20, size = np.size(A[0]))
    v = v.astype(np.double)
    
    lista_avalores= []
    lista_avectores= []
    
    for i in range(0,niter):

      v_ant = v
      v = np.matmul(A, v)
      norma = np.linalg.norm(v)
      v = v / norma
      lista_avectores.append(v)

      a = (v.T @ A @ v) / (v.T @ v)
      lista_avalores.append(a)
      
      if criterio_de_parada(v, v_ant, eps):
        break

    a = (v.T @ A @ v) / (v.T @ v)
    
    lista_error = lista_avalores.copy() 
    for i in range(len(lista_error)):
      lista_error[i] -= a
      if lista_error[i] < 0:
        lista_error[i] = lista_error[i] * -1


    return a, v, lista_avalores, lista_avectores, lista_error


def eigen(A, num=2, niter=10000, eps=1e-6):
    """
    Calculamos num autovalores y autovectores usando método de la potencia+deflación
    
    Para este metodo los autovalores deben der distintos en modulo y sos autovectores formar una base ortonormal.
    
    Observacion: En el caso de PCA, no hace falta que todos los autovalores tengan magnitudes
    distintas.

    """
    eigenvalues = []
    eigenvectors = np.zeros((A.shape[0], num))
    
    for i in range(num):
        a, v, la, lv, le = power_iteration(A, niter, eps)
        eigenvalues.append(a)   
        eigenvectors[:, i] = v  # Asignar v a la columna i
        temp = a * np.outer(v, v)
        A = A - temp
    
    return np.array(eigenvalues), eigenvectors