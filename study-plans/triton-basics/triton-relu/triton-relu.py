import torch
import triton
import triton.language as tl

# @triton.jit
# def sum_kernel(x_ptr, out_ptr, n, BLOCK_SIZE: tl.constexpr):
#     pid = tl.program_id(axis=0)
#     offsets = pid * BLOCK_SIZE + tl.arange(0, BLOCK_SIZE)
#     mask = offsets < n

#     x = tl.load(x_ptr + offsets, mask=mask, other=0.0)
#     block_sum = tl.sum(x, axis=0)
#     tl.atomic_add(out_ptr, block_sum)
    
@triton.jit
def relu_kernel(x_ptr, out_ptr, n, BLOCK_SIZE: tl.constexpr):
    # Write code here
    pid = tl.program_id(axis=0)
    offsets = pid * BLOCK_SIZE + tl.arange(0, BLOCK_SIZE)
    mask = offsets < n

    x = tl.load(x_ptr + offsets, mask=mask, other=0.0)
    bout = tl.maximum(x, 0.0)
    tl.store(out_ptr + offsets, bout, mask=mask)

    




    

def solve(x: torch.Tensor, out: torch.Tensor) -> None:
    """
    Launch relu_kernel: out = max(x, 0).
    """
    n = x.numel()
    BLOCK_SIZE = 1024
    grid = ((n + BLOCK_SIZE - 1) // BLOCK_SIZE,)
    relu_kernel[grid](x, out, n, BLOCK_SIZE=BLOCK_SIZE)