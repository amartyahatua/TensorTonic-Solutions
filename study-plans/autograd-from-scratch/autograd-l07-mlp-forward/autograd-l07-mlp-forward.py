import torch

def mlp_forward(inputs: torch.Tensor, weights: list[torch.Tensor], biases: list[torch.Tensor]) -> tuple:
    """
    Returns the final output tensor and a list of layer-output tensors.
    """
    mid_layer = []
    x = inputs

    for i in range(len(weights)):
        z = x @ weights[i].T + biases[i]
        x = torch.tanh(z)  # Apply activation and pass forward to next layer
        mid_layer.append(x)

    return x, mid_layer