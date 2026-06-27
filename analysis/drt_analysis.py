"""DRT (Distribution of Relaxation Times) Analysis Module

Calculates and analyzes the distribution of relaxation times from EIS data.
"""

import numpy as np
from scipy.optimize import minimize
from scipy.interpolate import interp1d
import matplotlib.pyplot as plt
from typing import Tuple


class DRTAnalyzer:
    """Calculate Distribution of Relaxation Times from EIS data."""
    
    def __init__(self, frequency: np.ndarray, impedance: np.ndarray):
        """Initialize DRT analyzer.
        
        Args:
            frequency: Array of measurement frequencies (Hz)
            impedance: Array of complex impedance values (Ω)
        """
        self.frequency = frequency
        self.impedance = impedance
        self.drt = None
        self.tau = None  # Relaxation times
        self.gamma = None  # DRT distribution
    
    def calculate_drt_tikhonov(self, reg_param: float = 0.01) -> Tuple[np.ndarray, np.ndarray]:
        """Calculate DRT using Tikhonov regularization.
        
        Args:
            reg_param: Regularization parameter (lambda)
            
        Returns:
            Tuple of (tau, gamma) - relaxation times and distribution
        """
        # Extract real and imaginary parts
        z_real = self.impedance.real
        z_imag = -self.impedance.imag
        
        # Logarithmic relaxation time scale
        n_tau = 100
        tau_min = 1 / (2 * np.pi * np.max(self.frequency))
        tau_max = 1 / (2 * np.pi * np.min(self.frequency))
        
        self.tau = np.logspace(np.log10(tau_min), np.log10(tau_max), n_tau)
        
        # Build kernel matrix for impedance calculation
        K = self._build_kernel_matrix(self.frequency, self.tau)
        
        # Solve with regularization
        KtK = K.T @ K
        Ktz = K.T @ z_imag
        
        # Add regularization
        L = self._build_l_matrix(n_tau, order=2)
        
        # Tikhonov solution
        gamma = np.linalg.solve(KtK + reg_param * (L.T @ L), Ktz)
        
        # Ensure non-negative solution
        gamma = np.maximum(gamma, 0)
        
        self.gamma = gamma
        return self.tau, self.gamma
    
    def _build_kernel_matrix(self, freq: np.ndarray, tau: np.ndarray) -> np.ndarray:
        """Build kernel matrix for DRT calculation.
        
        Args:
            freq: Frequency array
            tau: Relaxation time array
            
        Returns:
            Kernel matrix K of shape (n_freq, n_tau)
        """
        omega = 2 * np.pi * freq
        K = np.zeros((len(freq), len(tau)))
        
        for i, w in enumerate(omega):
            for j, t in enumerate(tau):
                wt = w * t
                K[i, j] = (wt) / (1 + wt**2)
        
        return K
    
    def _build_l_matrix(self, n: int, order: int = 2) -> np.ndarray:
        """Build regularization matrix (L-matrix).
        
        Args:
            n: Size of the matrix
            order: Order of regularization (1 or 2)
            
        Returns:
            L matrix for Tikhonov regularization
        """
        if order == 1:
            L = np.eye(n) - np.eye(n, k=1)
        elif order == 2:
            L = np.eye(n) - 2 * np.eye(n, k=1) + np.eye(n, k=2)
        else:
            raise ValueError(f"Order {order} not supported")
        
        return L[:-order]
    
    def plot_drt(self, save_path: str = None) -> None:
        """Plot DRT distribution.
        
        Args:
            save_path: Optional path to save the figure
        """
        if self.gamma is None:
            raise ValueError("DRT not calculated. Call calculate_drt_tikhonov() first.")
        
        plt.figure(figsize=(10, 6))
        plt.semilogx(self.tau, self.gamma, 'o-', linewidth=2, markersize=5)
        plt.xlabel('Relaxation Time τ (s)', fontsize=12)
        plt.ylabel('γ(τ) (S)', fontsize=12)
        plt.title('Distribution of Relaxation Times (DRT)', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3, which='both')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    def get_peak_tau(self) -> float:
        """Get the relaxation time at the DRT peak.
        
        Returns:
            Relaxation time corresponding to maximum gamma
        """
        if self.gamma is None:
            raise ValueError("DRT not calculated")
        
        peak_idx = np.argmax(self.gamma)
        return self.tau[peak_idx]


if __name__ == "__main__":
    print("DRT Analysis module ready. Import and use with EIS data.")
