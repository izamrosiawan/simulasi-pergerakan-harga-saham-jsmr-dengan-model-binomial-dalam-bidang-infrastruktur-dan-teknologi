import os
import pandas as pd
import numpy as np

class MonteCarloGBMEngine:
    def __init__(self, s0: float, mu: float, sigma: float):
        self.s0 = s0
        self.mu = mu
        self.sigma = sigma

    def simulate(self, days: int = 252, n_simulations: int = 1000, random_state: int = 42) -> np.ndarray:
        np.random.seed(random_state)
        dt = 1 / days
        price_paths = np.zeros((days + 1, n_simulations))
        price_paths[0] = self.s0
        
        for t in range(1, days + 1):
            z = np.random.standard_normal(n_simulations)
            price_paths[t] = price_paths[t - 1] * np.exp((self.mu - 0.5 * self.sigma ** 2) * dt + self.sigma * np.sqrt(dt) * z)
            
        return price_paths
