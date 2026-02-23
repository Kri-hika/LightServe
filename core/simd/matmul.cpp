// core/simd/matmul.cpp
// SIMD-accelerated matrix multiplication kernels (Week 4)

#include <cstddef>

// AVX2 / NEON optimised dense matmul
// Signature: matmul(A, B, C, M, N, K)
//   C[M x N] = A[M x K] * B[K x N]
void matmul(const float* A, const float* B, float* C,
            std::size_t M, std::size_t N, std::size_t K) {
    // TODO: implement SIMD matmul
    for (std::size_t i = 0; i < M; ++i) {
        for (std::size_t j = 0; j < N; ++j) {
            float acc = 0.0f;
            for (std::size_t k = 0; k < K; ++k) {
                acc += A[i * K + k] * B[k * N + j];
            }
            C[i * N + j] = acc;
        }
    }
}
