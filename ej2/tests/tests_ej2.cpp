#include <gtest/gtest.h>
#include <Eigen/Dense>
#include "ej2.h"

// Prueba para verificar el cálculo de los autovalores y autovectores
TEST(MetodoDeflacionTest, CalculoCorrecto) {
    // Definir una matriz de ejemplo
    Eigen::MatrixXd matriz(3, 3);
    matriz << 4, 1, 1,
              1, 3, 1,
              1, 1, 2;

    // Vector inicial para el método de potencia
    Eigen::VectorXd vector(3);
    vector << 1, 1, 1;

    // Número de iteraciones y tolerancia
    int niter = 1000;
    double eps = 1e-6;

    // Llamar a la función de deflación
    auto resultados = metodoDeflacion(matriz, vector, niter, eps);

    // Obtener los autovalores y autovectores resultantes
    Eigen::VectorXd autovalores = resultados.first;
    Eigen::MatrixXd autovectores = resultados.second;

    // Definir los autovalores esperados (aproximadamente)
    Eigen::VectorXd autovaloresEsperados(3);
    autovaloresEsperados << 5.2361, 3.0, 0.7639;

    // Comparar los autovalores calculados con los esperados
    for (int i = 0; i < autovalores.size(); ++i) {
        EXPECT_NEAR(autovalores(i), autovaloresEsperados(i), 1e-4);
    }

    // Verificar que los autovectores sean ortonormales (usando productos punto cercanos a 0 o 1)
    for (int i = 0; i < autovectores.cols(); ++i) {
        for (int j = i + 1; j < autovectores.cols(); ++j) {
            double dot_product = autovectores.col(i).dot(autovectores.col(j));
            EXPECT_NEAR(dot_product, 0.0, 1e-4);
        }
        double norm = autovectores.col(i).norm();
        EXPECT_NEAR(norm, 1.0, 1e-4);
    }
}
// Prueba para verificar el cálculo de los autovalores y autovectores
TEST(MetodoDeflacionTest, ComparacionConEigenSolver) {
    // Definir una matriz de ejemplo
    Eigen::MatrixXd matriz(3, 3);
    matriz << 4, 1, 1,
              1, 3, 1,
              1, 1, 2;

    // Vector inicial para el método de potencia
    Eigen::VectorXd vector(3);
    vector << 1, 1, 1;

    // Número de iteraciones y tolerancia
    int niter = 1000;
    double eps = 1e-6;

    // Llamar a la función de deflación
    auto resultados = metodoDeflacion(matriz, vector, niter, eps);

    // Obtener los autovalores y autovectores resultantes
    Eigen::VectorXd autovalores = resultados.first;
    Eigen::MatrixXd autovectores = resultados.second;

    // Obtener autovalores y autovectores con EigenSolver
    Eigen::EigenSolver<Eigen::MatrixXd> solver(matriz);
    Eigen::VectorXd autovaloresSolver = solver.eigenvalues().real();
    Eigen::MatrixXd autovectoresSolver = solver.eigenvectors().real();

    // Comparar los autovalores calculados con los obtenidos mediante EigenSolver
    for (int i = 0; i < autovalores.size(); ++i) {
        EXPECT_NEAR(autovalores(i), autovaloresSolver(i), 1e-4);
    }

    // Comparar los autovectores calculados con los obtenidos mediante EigenSolver
    for (int i = 0; i < autovectores.cols(); ++i) {
        for (int j = 0; j < autovectores.cols(); ++j) {
            double dot_product = autovectores.col(i).dot(autovectoresSolver.col(j));
            EXPECT_NEAR(dot_product, (i == j) ? 1.0 : 0.0, 1e-4);
        }
    }
}

// Función principal de Google Test
int main(int argc, char **argv) {
    ::testing::InitGoogleTest(&argc, argv);
    return RUN_ALL_TESTS();
}
