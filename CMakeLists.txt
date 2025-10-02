cmake_minimum_required(VERSION 3.10)
project(EcoSim)


set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)


find_package(SFML 2.5 COMPONENTS graphics window system REQUIRED)


file(GLOB SOURCES src/*.cpp)


add_executable(EcoSim ${SOURCES})


target_link_libraries(EcoSim sfml-graphics sfml-window sfml-system)
