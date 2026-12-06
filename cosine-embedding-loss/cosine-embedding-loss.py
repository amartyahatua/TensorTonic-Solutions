import math
import numpy as np



def cosine_embedding_loss(
    x1: list, x2: list, label: int, margin: float = 0.0
) -> float:
  """Returns the cosine embedding loss as a float."""
  x1 = np.asarray(x1, dtype=float)
  x2 = np.asarray(x2, dtype=float)

  norm_product = np.linalg.norm(x1) * np.linalg.norm(x2)
  cos_val = np.dot(x1, x2) / max(norm_product, 1e-8)

  if label == 1:
    loss = 1.0 - cos_val
  elif label == -1:
    loss = max(0.0, cos_val - margin)
  else:
    raise ValueError("label must be either 1 or -1")

  return float(loss)

    