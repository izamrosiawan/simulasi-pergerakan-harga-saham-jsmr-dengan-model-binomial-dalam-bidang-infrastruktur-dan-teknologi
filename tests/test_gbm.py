import pytest
import numpy as np
from src.gbm_engine import MonteCarloGBMEngine

def test_monte_carlo_gbm_simulation():
    engine = MonteCarloGBMEngine(s0=4500.0, mu=0.10, sigma=0.25)
    paths = engine.simulate(days=30, n_simulations=100)
    
    assert paths.shape == (31, 100)
    assert np.all(paths[0] == 4500.0)
    assert np.all(paths > 0) # Harga saham geometrik Brownian motion tidak boleh negatif
