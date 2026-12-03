from conan import ConanFile
from conan.tools.cmake import CMake, CMakeDeps, CMakeToolchain, cmake_layout
from conan.tools.build import check_min_cppstd


class PerceptionCoreConan(ConanFile):
    name = "perception-core"
    version = "0.1.0"
    package_type = "static-library"

    settings = "os", "arch", "compiler", "build_type"

    test_requires = "gtest/1.18.0"

    exports_sources = (
        "CMakeLists.txt",
        "cmake/*",
        "include/*",
        "src/*",
        "examples/*",
        "tests/*",
    )

    def validate(self):
        check_min_cppstd(self, "20")

    def layout(self):
        cmake_layout(self)

    def generate(self):
        CMakeDeps(self).generate()
        CMakeToolchain(self).generate()

    def build(self):
        cmake = CMake(self)
        cmake.configure(variables={
            "BUILD_SHARED_LIBS": False,
            "ENABLE_SANITIZERS": False,
            "ENABLE_CLANG_TIDY": False,
        })
        cmake.build()

    def package(self):
        cmake = CMake(self)
        cmake.install()

    def package_info(self):
        self.cpp_info.libs = ["perception_core"]
        self.cpp_info.set_property("cmake_file_name", "PerceptionCore")
        self.cpp_info.set_property("cmake_target_name", "perception::core")

    def requirements(self):
        self.requires("eigen/3.4.1", transitive_headers=True)
