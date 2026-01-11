#include <iostream>
#include <Eigen/Dense>
#include <fstream>
#include <dlfcn.h>
#include <string>
#include <ctime> // Para std::time y std::srand

// metod potencia, esta forma utiliza el metodo de parada calculando el proudcto punto entre mi nuevo vector y el anterior
std::pair<double,Eigen::VectorXd> metodoPotencia(double* matriz, int niter, double eps, ){
    Eigen::Map<MatrixXd> mat(matriz, rows, cols);
    Eigen::VectorXd vec(Eigen::VectorXd::Random(cols));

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
    res = std::make_pair(avalor,vector);
}

//////////////////////////////////////////////////////////////////////////////
// creo el metodo de deflacion
void metodoDeflacion (Eigen::MatrixXd matriz, int niter,double eps){
    Eigen::VectorXd autovalores(matriz.rows());
    Eigen::MatrixXd autovectores(matriz.rows(),matriz.rows());
    for(int i =0;i<matriz.rows(); i++){
        auto resultadoMetPot = metodoPotencia(matriz,vector,niter,eps);
        autovalores(i) = resultadoMetPot.first;
        autovectores.col(i) = resultadoMetPot.second;
        matriz = matriz-autovalores(i)*autovectores.col(i)*autovectores.col(i).transpose();
    }

}

int main() {
    

    
    return 0;
}