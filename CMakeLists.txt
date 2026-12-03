cmake_minimum_required(VERSION 3.28)

project(
    perception_core
    VERSION 0.1.0
    LANGUAGES CXX
)

set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

option(ENABLE_CLANG_TIDY "Enable static analysis with clang-tidy" OFF)

set(CLANG_TIDY_EXTRA_ARGS "" CACHE STRING "Additional clang-tidy arguments")

if(ENABLE_CLANG_TIDY)
    find_program(CLANG_TIDY_EXECUTABLE NAMES clang-tidy REQUIRED)

    set(CMAKE_CXX_CLANG_TIDY
        "${CLANG_TIDY_EXECUTABLE}"
        ${CLANG_TIDY_EXTRA_ARGS}
    )
endif()

add_library(perception_project_warnings INTERFACE)

add_library(
    perception::project_warnings
    ALIAS
    perception_project_warnings
)

target_compile_options(
    perception_project_warnings
    INTERFACE
        -Wall
        -Wextra
        -Wpedantic
)

option(ENABLE_SANITIZERS "Enable ASan and UBSan" OFF)

add_library(perception_project_sanitizers INTERFACE)

add_library(
    perception::project_sanitizers
    ALIAS
    perception_project_sanitizers
)

if(ENABLE_SANITIZERS)
    target_compile_options(
        perception_project_sanitizers
        INTERFACE
            -fsanitize=address,undefined
            -fno-omit-frame-pointer
    )

    target_link_options(
        perception_project_sanitizers
        INTERFACE
            -fsanitize=address,undefined
    )
endif()

find_package(Eigen3 CONFIG REQUIRED)

add_library(
    perception_core
    src/version.cpp
)

add_library(
    perception::core
    ALIAS
    perception_core
)

target_compile_features(
    perception_core
    PUBLIC
        cxx_std_20
)

set_target_properties(
    perception_core
    PROPERTIES
        CXX_EXTENSIONS OFF
)

target_include_directories(
    perception_core
    PUBLIC
        ${CMAKE_CURRENT_SOURCE_DIR}/include
)

target_link_libraries(
    perception_core
    PRIVATE
        perception::project_warnings
        perception::project_sanitizers
    PUBLIC
        Eigen3::Eigen
)

add_executable(
    perception_core_version_example
    examples/version_example.cpp
)

target_link_libraries(
    perception_core_version_example
    PRIVATE
        perception::core
        perception::project_warnings
        perception::project_sanitizers
)

include(CTest)

if(BUILD_TESTING)
    add_subdirectory(tests)
endif()