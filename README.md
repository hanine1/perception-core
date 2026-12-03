# Perception Core

![CI](https://github.com/hanine1/perception-core/actions/workflows/ci.yml/badge.svg?branch=main)

A modern C++20 foundation for robotics and autonomous vehicle perception, designed for modularity, reliability, and reproducibility.

## Features

- Modern C++20 and target-based CMake.
- Dependency management with Conan 2.
- Eigen for mathematical operations.
- Unit testing with GoogleTest and CTest.
- Code formatting and static analysis with Clang.
- AddressSanitizer and UndefinedBehaviorSanitizer.
- Continuous integration with GCC 13 and Clang 18.
- Reusable CMake and Conan packages.

## Project Structure

| Directory | Description |
|---|---|
| `include/` | Public headers |
| `src/` | Library implementation |
| `tests/` | Unit tests |
| `examples/` | Usage examples |
| `cmake/` | CMake package configuration |
| `conan/profiles/` | Build profiles |
| `test_package/` | Conan package integration tests |
| `tools/` | Development tool requirements |
| `.github/workflows/` | CI configuration |

## Requirements

- C++20-compatible compiler
- CMake >= 3.28
- Ninja
- Python 3.12
- Conan 2

## Build and Test

```bash
python3 -m venv .venv-tools
source .venv-tools/bin/activate
pip install -r tools/requirements.txt

conan install . \
    -pr:h conan/profiles/linux-gcc13-debug \
    -pr:b conan/profiles/linux-gcc13-debug \
    --build=missing

cmake --preset conan-debug
cmake --build --preset conan-debug
ctest --test-dir build/Debug --output-on-failure
```

## Build Options

| Option | Default | Description |
|---|---|---|
| `BUILD_TESTING` | ON | Enable unit tests |
| `ENABLE_CLANG_TIDY` | OFF | Enable static analysis |
| `ENABLE_SANITIZERS` | OFF | Enable ASan and UBSan |

## Create a Conan Package

```bash
conan create . \
    -pr:h conan/profiles/linux-gcc13-debug \
    -pr:b conan/profiles/linux-gcc13-debug \
    --build=missing
```

## Usage

```cmake
find_package(PerceptionCore CONFIG REQUIRED)

target_link_libraries(my_target PRIVATE perception::core)
```

## Roadmap

- [x] Project infrastructure
- [x] Dependency management
- [x] Testing and code quality
- [x] Continuous integration
- [x] Library packaging
- [ ] Geometry primitives
- [ ] Spatial transformations
- [ ] Bounding box operations
- [ ] Point cloud utilities