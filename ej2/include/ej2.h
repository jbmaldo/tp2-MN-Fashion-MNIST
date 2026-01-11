#ifndef EJ2_H
#define EJ2_H
#include <Eigen/Dense>

std::pair<Eigen::VectorXd,Eigen::MatrixXd> metodoDeflacion (Eigen::MatrixXd matriz, Eigen::VectorXd vector,int niter,double eps);

#endif // MY_CODE_H
