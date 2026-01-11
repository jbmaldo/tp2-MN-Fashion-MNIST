cmake_minimum_required(VERSION 3.10)
project(met_num)

# Establecer el estándar de C++
set(CMAKE_CXX_STANDARD 17)

# Incluir directorios
include_directories(include)

# Agregar las fuentes
add_library(ej2 src/ej2.cpp)

# Encontrar Google Test
find_package(GTest REQUIRED)
include_directories(${GTEST_INCLUDE_DIRS})

# Agregar el ejecutable de pruebas
add_executable(runTests tests/tests_ej2.cpp)

# Enlazar Google Test y las fuentes
target_link_libraries(runTests ${GTEST_LIBRARIES} pthread ej2)
