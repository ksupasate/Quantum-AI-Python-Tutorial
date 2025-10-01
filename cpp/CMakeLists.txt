cmake_minimum_required(VERSION 3.15)
project(QuantumSimulatorCpp VERSION 1.0 LANGUAGES CXX)

# Set C++ standard
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Compiler flags for optimization
if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
    set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -O3 -march=native -Wall -Wextra")
elseif(CMAKE_CXX_COMPILER_ID MATCHES "MSVC")
    set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} /O2 /W4")
endif()

# Add executable
add_executable(quantum_simulator quantum_simulator.cpp)

# Optional: Link with OpenMP for parallelization
find_package(OpenMP)
if(OpenMP_CXX_FOUND)
    target_link_libraries(quantum_simulator PUBLIC OpenMP::OpenMP_CXX)
    message(STATUS "OpenMP found and enabled")
else()
    message(STATUS "OpenMP not found, building without parallel support")
endif()

# Optional: Link with Eigen library for advanced linear algebra
# Uncomment if you want to use Eigen (more optimized matrix operations)
# find_package(Eigen3 REQUIRED)
# target_link_libraries(quantum_simulator PUBLIC Eigen3::Eigen)

# Set output directory
set_target_properties(quantum_simulator
    PROPERTIES
    RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/bin"
)

# Print build information
message(STATUS "Building Quantum Simulator (C++)")
message(STATUS "C++ Compiler: ${CMAKE_CXX_COMPILER_ID}")
message(STATUS "C++ Standard: ${CMAKE_CXX_STANDARD}")
message(STATUS "Build Type: ${CMAKE_BUILD_TYPE}")
