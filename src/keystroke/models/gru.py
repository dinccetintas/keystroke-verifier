"""The sequence encoder (decision 008, item 8; pooling: decision 010, choice 1).

Per position the GRU reads the five input numbers of ``models.tensors`` (hold, flight, their
missing indicators, the shift bit) and an 8-dimensional learned embedding of the physical key.
A bidirectional GRU (2 layers × 64 units) gives 10 outputs of 128. Pooling C: their mean and
standard deviation over the 10 positions (256), then one linear layer to d = 64. Only the
window's own positions are pooled, so a window's embedding does not depend on its batch.
"""

import torch
from torch import nn

from keystroke.models.tensors import N_FEATURES
from keystroke.models.windows import KEY_VOCAB

KEY_DIM = 8
HIDDEN = 64
LAYERS = 2
EMBED_DIM = 64
EPS = 1e-5  # floor inside the square root: finite gradient when all positions are equal


def mean_std_pool(outputs: torch.Tensor) -> torch.Tensor:
    """Concatenate the mean and ``sqrt(var + EPS)`` over time of ``(n, T, c)`` outputs."""
    mean = outputs.mean(dim=1)
    var = outputs.var(dim=1, unbiased=False)
    return torch.cat([mean, torch.sqrt(var + EPS)], dim=-1)


class GRUEncoder(nn.Module):
    """Key embedding + bidirectional GRU + mean/sd pooling + linear projection."""

    def __init__(self, seed: int) -> None:
        """Initialise every weight from ``seed`` (PyTorch's default initialisers)."""
        super().__init__()
        torch.manual_seed(seed)
        self.key = nn.Embedding(len(KEY_VOCAB), KEY_DIM)
        self.gru = nn.GRU(
            input_size=N_FEATURES + KEY_DIM,
            hidden_size=HIDDEN,
            num_layers=LAYERS,
            batch_first=True,
            bidirectional=True,
        )
        self.project = nn.Linear(2 * 2 * HIDDEN, EMBED_DIM)

    def forward(self, features: torch.Tensor, key: torch.Tensor) -> torch.Tensor:
        """Embed ``(n, 10, 5)`` features and ``(n, 10)`` key indices into ``(n, 64)``."""
        outputs, _ = self.gru(torch.cat([features, self.key(key)], dim=-1))
        return self.project(mean_std_pool(outputs))
