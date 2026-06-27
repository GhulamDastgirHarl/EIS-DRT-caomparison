"""Comparative Analysis Module

Compares DRT profiles between Sr and Cr nanocomposite samples.
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from eis_analysis import EISAnalyzer
from drt_analysis import DRTAnalyzer


class SampleComparator:
    """Compare EIS and DRT characteristics between two samples."""
    
    def __init__(self, sample1_name: str, sample2_name: str):
        """Initialize comparator.
        
        Args:
            sample1_name: Name of first sample (e.g., 'Sr')
            sample2_name: Name of second sample (e.g., 'Cr')
        """
        self.sample1_name = sample1_name
        self.sample2_name = sample2_name
        self.sample1_drt = None
        self.sample2_drt = None
    
    def load_and_analyze(self, data_dir1: str, file1: str, 
                         data_dir2: str, file2: str) -> None:
        """Load data and calculate DRT for both samples.
        
        Args:
            data_dir1: Directory for sample 1 data
            file1: Filename for sample 1
            data_dir2: Directory for sample 2 data
            file2: Filename for sample 2
        """
        # Analyze sample 1
        analyzer1 = EISAnalyzer(data_dir1)
        analyzer1.load_data(file1)
        freq1, imp1 = analyzer1.extract_impedance()
        
        drt1 = DRTAnalyzer(freq1, imp1)
        drt1.calculate_drt_tikhonov()
        self.sample1_drt = drt1
        
        # Analyze sample 2
        analyzer2 = EISAnalyzer(data_dir2)
        analyzer2.load_data(file2)
        freq2, imp2 = analyzer2.extract_impedance()
        
        drt2 = DRTAnalyzer(freq2, imp2)
        drt2.calculate_drt_tikhonov()
        self.sample2_drt = drt2
    
    def compare_drt_profiles(self, save_path: str = None) -> None:
        """Plot DRT profiles side-by-side for comparison.
        
        Args:
            save_path: Optional path to save the figure
        """
        if self.sample1_drt is None or self.sample2_drt is None:
            raise ValueError("Both samples must be analyzed first")
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        # Sample 1
        axes[0].semilogx(self.sample1_drt.tau, self.sample1_drt.gamma, 
                        'o-', linewidth=2, markersize=5, color='blue')
        axes[0].set_title(f'{self.sample1_name} Nanocomposite', fontsize=12, fontweight='bold')
        axes[0].set_xlabel('Relaxation Time τ (s)', fontsize=11)
        axes[0].set_ylabel('γ(τ) (S)', fontsize=11)
        axes[0].grid(True, alpha=0.3, which='both')
        
        # Sample 2
        axes[1].semilogx(self.sample2_drt.tau, self.sample2_drt.gamma, 
                        'o-', linewidth=2, markersize=5, color='red')
        axes[1].set_title(f'{self.sample2_name} Nanocomposite', fontsize=12, fontweight='bold')
        axes[1].set_xlabel('Relaxation Time τ (s)', fontsize=11)
        axes[1].set_ylabel('γ(τ) (S)', fontsize=11)
        axes[1].grid(True, alpha=0.3, which='both')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    def compare_drt_overlay(self, save_path: str = None) -> None:
        """Plot DRT profiles overlaid for direct comparison.
        
        Args:
            save_path: Optional path to save the figure
        """
        if self.sample1_drt is None or self.sample2_drt is None:
            raise ValueError("Both samples must be analyzed first")
        
        plt.figure(figsize=(10, 6))
        
        # Normalize for better comparison
        gamma1_norm = self.sample1_drt.gamma / np.max(self.sample1_drt.gamma)
        gamma2_norm = self.sample2_drt.gamma / np.max(self.sample2_drt.gamma)
        
        plt.semilogx(self.sample1_drt.tau, gamma1_norm, 'o-', linewidth=2, 
                    markersize=5, label=f'{self.sample1_name}', color='blue')
        plt.semilogx(self.sample2_drt.tau, gamma2_norm, 's-', linewidth=2, 
                    markersize=5, label=f'{self.sample2_name}', color='red')
        
        plt.xlabel('Relaxation Time τ (s)', fontsize=12)
        plt.ylabel('Normalized γ(τ)', fontsize=12)
        plt.title('DRT Comparison: Sr vs Cr Nanocomposites', fontsize=14, fontweight='bold')
        plt.legend(fontsize=11)
        plt.grid(True, alpha=0.3, which='both')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    def print_summary(self) -> None:
        """Print summary statistics for both samples."""
        if self.sample1_drt is None or self.sample2_drt is None:
            raise ValueError("Both samples must be analyzed first")
        
        tau1_peak = self.sample1_drt.get_peak_tau()
        tau2_peak = self.sample2_drt.get_peak_tau()
        
        print(f"\n{'='*50}")
        print(f"DRT Comparison Summary")
        print(f"{'='*50}")
        print(f"\n{self.sample1_name} Nanocomposite:")
        print(f"  Peak relaxation time: {tau1_peak:.3e} s")
        print(f"  Max gamma: {np.max(self.sample1_drt.gamma):.3f} S")
        
        print(f"\n{self.sample2_name} Nanocomposite:")
        print(f"  Peak relaxation time: {tau2_peak:.3e} s")
        print(f"  Max gamma: {np.max(self.sample2_drt.gamma):.3f} S")
        
        print(f"\nRelative difference in peak τ: {abs(tau1_peak - tau2_peak) / tau1_peak * 100:.1f}%")
        print(f"{'='*50}\n")


if __name__ == "__main__":
    print("Comparison module ready. Update with your data files.")
