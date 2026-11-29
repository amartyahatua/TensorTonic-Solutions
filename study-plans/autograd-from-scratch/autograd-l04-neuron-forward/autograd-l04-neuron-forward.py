import torch

def neuron_forward(inputs: torch.Tensor, weights: torch.Tensor, bias: torch.Tensor) -> tuple:
    """
    Returns a tuple of scalar tensors: preactivation and tanh output.
    """
    
    inter = torch.dot(inputs, weights)
    preactivation = inter + bias
    result = torch.tanh(preactivation)
    py_tuple = (preactivation, result)
    return py_tuple