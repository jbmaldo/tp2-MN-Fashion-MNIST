%%file eigen_ctypes_test.cpp
#include <iostream>
#include <eigen3/Eigen/Dense>
#include <dlfcn.h>

using namespace Eigen;

extern "C" {
    struct Result {
        VectorXd autovalores;
        MatrixXd autovectores;
    };

    std::pair<double, VectorXd> metodoPotencia(Eigen::MatrixXd mat, int niter, double eps) {
        
        Eigen::VectorXd vec(Eigen::VectorXd::Random(mat.rows()));

        double avalor=0;
        for(int i =0;i<niter; i++){
            Eigen::VectorXd vectorViejo = vec/vec.norm();
            vec = mat * vec;
            vec = vec/ vec.norm();
            avalor = (vec.transpose() * mat * vec );
            avalor = avalor/(vec.transpose() * vec);
            
            if(vec.dot(vectorViejo)< eps){//uso producto punto
                break;
            }
        }
        return std::make_pair(avalor, vec);
    }


    void metodoDeflacion (double* matrix, int rows, int cols, int niter, double eps, double* autovectoresi, double* autovaloresi){
        Eigen::Map<MatrixXd> matriz(matrix, rows, cols);
        Eigen::Map<MatrixXd> autovectores(autovectoresi, rows, cols);
        Eigen::Map<VectorXd> autovalores(autovaloresi, cols);
        for(int i =0;i<niter; i++){
            auto resultadoMetPot = metodoPotencia(matriz,10000,eps);
            autovalores(i) = resultadoMetPot.first;
            autovectores.col(i) = resultadoMetPot.second;
            matriz = matriz-autovalores(i)*autovectores.col(i)*autovectores.col(i).transpose();
        }
    }

}