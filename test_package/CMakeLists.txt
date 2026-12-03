cmake_minimum_required(VERSION 3.28)

project(PerceptionCoreTest LANGUAGES CXX)

find_package(PerceptionCore CONFIG REQUIRED)

add_executable(consumer src/main.cpp)

target_link_libraries(consumer PRIVATE perception::core)