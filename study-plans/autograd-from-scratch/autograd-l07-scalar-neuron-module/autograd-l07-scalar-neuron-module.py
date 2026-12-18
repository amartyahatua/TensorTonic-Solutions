import torch

def scalar_neuron_module(inputs: torch.Tensor, weights: torch.Tensor, bias: torch.Tensor, nonlinear: bool) -> torch.Tensor:
    """
    Returns a scalar tensor preserving the input dtype and device.
    """
    add = inputs@weights.T + bias
    if nonlinear:
        result = torch.tanh(add)
        return result
    else:
        return add 
