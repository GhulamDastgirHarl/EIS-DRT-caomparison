"""EIS Data Processing and Visualization Module

Handles import, validation, and visualization of electrochemical impedance spectroscopy data.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from typing import Tuple, Dict


class EISAnalyzer:
    """Process and analyze EIS data from impedance measurements."""
    
    def __init__(self, data_dir: str):
        """Initialize EIS analyzer with data directory.
        
        Args:
            data_dir: Path to directory containing EIS data files
        """
        self.data_dir = Path(data_dir)
        self.data = None
        self.frequency = None
        self.impedance = None
    
    def load_data(self, filename: str) -> pd.DataFrame:
        """Load EIS data from file (CSV or Excel).
        
        Args:
            filename: Name of the data file
            
        Returns:
            DataFrame containing frequency and impedance data
        """
        file_path = self.data_dir / filename
        
        if file_path.suffix.lower() == '.xlsx':
            self.data = pd.read_excel(file_path)
        elif file_path.suffix.lower() == '.csv':
            self.data = pd.read_csv(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_path.suffix}")
        
        return self.data
    
    def extract_impedance(self) -> Tuple[np.ndarray, np.ndarray]:
        """Extract frequency and impedance from loaded data.
        
        Returns:
            Tuple of (frequency, impedance) arrays
        """
        if self.data is None:
            raise ValueError("No data loaded. Call load_data() first.")
        
        # Adjust column names based on your data format
        # Common formats: 'Frequency (Hz)', 'Z_real', 'Z_imag'
        self.frequency = self.data.iloc[:, 0].values
        
        # Assume complex impedance in the format Z' and Z''
        z_real = self.data.iloc[:, 1].values
        z_imag = self.data.iloc[:, 2].values
        
        self.impedance = z_real + 1j * z_imag
        
        return self.frequency, self.impedance
    
    def plot_nyquist(self, save_path: str = None) -> None:
        """Plot Nyquist diagram (Im(Z) vs Re(Z)).
        
        Args:
            save_path: Optional path to save the figure
        """
        if self.impedance is None:
            raise ValueError("No impedance data. Call extract_impedance() first.")
        
        plt.figure(figsize=(10, 8))
        plt.plot(-self.impedance.imag, self.impedance.real, 'o-', linewidth=2, markersize=4)
        plt.xlabel('$-Z^{\\prime\\prime}$ (Ω)', fontsize=12)
        plt.ylabel('$Z^{\\prime}$ (Ω)', fontsize=12)
        plt.title('Nyquist Diagram', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3)
        plt.axis('equal')
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_bode(self, save_path: str = None) -> None:
        """Plot Bode diagram (|Z| and phase vs frequency).
        
        Args:
            save_path: Optional path to save the figure
        """
        if self.impedance is None:
            raise ValueError("No impedance data. Call extract_impedance() first.")
        
        magnitude = np.abs(self.impedance)
        phase = np.angle(self.impedance, deg=True)
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
        
        ax1.loglog(self.frequency, magnitude, 'o-', linewidth=2, markersize=4)
        ax1.set_ylabel('|Z| (Ω)', fontsize=12)
        ax1.set_title('Bode Diagram', fontsize=14, fontweight='bold')
        ax1.grid(True, alpha=0.3, which='both')
        
        ax2.semilogx(self.frequency, phase, 'o-', linewidth=2, markersize=4)
        ax2.set_xlabel('Frequency (Hz)', fontsize=12)
        ax2.set_ylabel('Phase (°)', fontsize=12)
        ax2.grid(True, alpha=0.3, which='both')
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()


if __name__ == "__main__":
    # Example usage
    analyzer = EISAnalyzer("data/z60_sr")
    # analyzer.load_data("your_file.xlsx")
    # analyzer.extract_impedance()
    # analyzer.plot_nyquist("results/plots/nyquist_sr.png")
    # analyzer.plot_bode("results/plots/bode_sr.png")
    print("EIS Analysis module ready. Update with your data files.")
