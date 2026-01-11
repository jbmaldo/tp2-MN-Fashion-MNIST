import ctypes
import numpy as np

class sharedlib():
    dlclose = ctypes.CDLL(None).dlclose  # This WON'T work on Win
    dlclose.argtypes = (ctypes.c_void_p,)

    def __init__(self, path, method, *args):
        self.lib = ctypes.cdll.LoadLibrary(f'./{path}')

        # Se explicitan los tipos de los argumentos para el método deseado
        self.method_object = getattr(self.lib, method)
        self.method_object.argtypes = args

    def __call__(self, *args):
        return self.method_object(*args)

    def unload(self):
        while self.dlclose(self.lib._handle)!=-1:
            pass

lib = sharedlib('eigen_ctypes_test.so', 'metodoDeflacion',
                                                                ctypes.POINTER(ctypes.c_double),
                                                                ctypes.c_int,
                                                                ctypes.c_int,
                                                                ctypes.c_int,
                                                                ctypes.c_double,
                                                                ctypes.POINTER(ctypes.c_double),
                                                                ctypes.POINTER(ctypes.c_double),
                                                            )

# Creamos la matriz de entrada
N = 10
D = np.diag(range(N, 0, -1))

v = np.ones((D.shape[0], 1))
v = v / np.linalg.norm(v)

# Matriz de Householder
B = np.eye(D.shape[0]) - 2 * (v @ v.T)

A = B.T @ D @ B

A = np.asfortranarray(A)
rows, cols = A.shape


# Definimos el vector donde se van a guardar los resultados

niter = 10
autovalores = np.zeros([1,A.shape[0]])
autovectores = np.zeros([A.shape[0], A.shape[1]])
eps = 1e-6
# Llamamos a nuestra función en C++ pasando los argumentos de entrada
lib(
    A.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    ctypes.c_int(rows),
    ctypes.c_int(cols),
    ctypes.c_int(niter),
    ctypes.c_double(eps),
    autovectores.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    autovalores.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    
)

lib.unload() # para poder recompilar la lib hay que cerrarla
autovalores
autovectores