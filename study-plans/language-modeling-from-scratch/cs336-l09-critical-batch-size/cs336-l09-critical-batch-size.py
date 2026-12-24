import torch

def critical_batch_size(
    batch_sizes: torch.Tensor, 
    steps_to_target: torch.Tensor, 
    reached_mask: torch.Tensor
) -> dict:
    """
    Returns a dict: examples (list of float | None), min_steps (float), 
    min_examples (float), critical_batch_size (float).
    """
    mask = reached_mask.bool()
    
    # Cast to float32/float64 to ensure float arithmetic
    batch_sizes_f = batch_sizes.float()
    steps_f = steps_to_target.float()
    E_i = batch_sizes_f * steps_f

    # Build input-aligned list with None at unreached positions
    examples = [
        float(val) if reached else None 
        for val, reached in zip(E_i.tolist(), mask.tolist())
    ]

    # Filter to only reached runs for minima calculations
    valid_steps = steps_f[mask]
    valid_examples = E_i[mask]

    min_steps = float(torch.min(valid_steps).item())
    min_examples = float(torch.min(valid_examples).item())
    cbs = float(min_examples / min_steps)

    return {
        "examples": examples,
        "min_steps": min_steps,
        "min_examples": min_examples,
        "critical_batch_size": cbs,
    }
