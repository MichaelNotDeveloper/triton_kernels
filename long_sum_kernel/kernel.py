import torch
import triton
import triton.language as tl

@triton.jit
def _long_sum_kernel(x_ptr, out_ptr, N0, T, B1: tl.constexpr):
    # YOUR CODE HERE


def sum_triton(x: torch.Tensor) -> torch.Tensor:
    # YOUR CODE HERE