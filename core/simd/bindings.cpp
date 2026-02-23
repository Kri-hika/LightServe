// core/simd/bindings.cpp
// pybind11 bindings exposing SIMD kernels to Python (Week 4)

#include <pybind11/pybind11.h>
#include <pybind11/numpy.h>

namespace py = pybind11;

// Forward declaration
void matmul(const float* A, const float* B, float* C,
            std::size_t M, std::size_t N, std::size_t K);

PYBIND11_MODULE(lightserve_simd, m) {
    m.doc() = "LightServe SIMD kernels";

    m.def("matmul",
        [](py::array_t<float> A, py::array_t<float> B) {
            auto ra = A.unchecked<2>();
            auto rb = B.unchecked<2>();
            std::size_t M = ra.shape(0), K = ra.shape(1), N = rb.shape(1);
            py::array_t<float> C({M, N});
            auto rc = C.mutable_unchecked<2>();
            matmul(ra.data(0, 0), rb.data(0, 0), rc.mutable_data(0, 0), M, N, K);
            return C;
        },
        "SIMD matrix multiplication: C = A @ B");
}
