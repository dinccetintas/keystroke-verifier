"""The GRU encoder of decisions 008 (item 8) and 010 (pooling C)."""

import numpy as np
import torch

from keystroke.models.gru import EPS, GRUEncoder, mean_std_pool
from keystroke.models.tensors import N_FEATURES
from keystroke.models.windows import KEY_VOCAB, WINDOW


def _batch(n: int = 6, seed: int = 0):
    rng = np.random.default_rng(seed)
    features = torch.from_numpy(rng.normal(size=(n, WINDOW, N_FEATURES)).astype(np.float32))
    key = torch.from_numpy(rng.integers(0, len(KEY_VOCAB), size=(n, WINDOW)))
    return features, key


def test_pooling_is_mean_and_floored_standard_deviation_over_time():
    x = torch.tensor([[[1.0, 0.0], [3.0, 0.0]]])  # one window, 2 positions, 2 channels
    pooled = mean_std_pool(x)
    expected = [2.0, 0.0, (1.0 + EPS) ** 0.5, EPS**0.5]
    np.testing.assert_allclose(pooled.numpy()[0], expected, rtol=1e-6)


def test_pooling_gradient_is_finite_when_positions_are_equal():
    x = torch.ones(1, WINDOW, 3, requires_grad=True)
    mean_std_pool(x).sum().backward()
    assert torch.isfinite(x.grad).all()


def test_encoder_maps_windows_to_d_dimensions():
    out = GRUEncoder(seed=0)(*_batch())
    assert out.shape == (6, 64)


def test_same_seed_same_weights_different_seed_different():
    a, b, c = GRUEncoder(seed=1), GRUEncoder(seed=1), GRUEncoder(seed=2)
    batch = _batch()
    torch.testing.assert_close(a(*batch), b(*batch))
    assert not torch.allclose(a(*batch), c(*batch))


def test_a_window_is_embedded_independently_of_its_batch():
    encoder = GRUEncoder(seed=0).eval()
    features, key = _batch(n=6)
    with torch.no_grad():
        alone = encoder(features[:1], key[:1])
        together = encoder(features, key)[:1]
    torch.testing.assert_close(alone, together)
