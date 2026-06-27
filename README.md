# EIS-DRT Comparison: Sr and Cr Nanocomposites

A comparative analysis of Electrochemical Impedance Spectroscopy (EIS) data and Distribution of Relaxation Times (DRT) between Strontium (Sr) and Chromium (Cr) nanocomposite samples.

## Project Overview

This project analyzes and compares EIS measurements from Sr and Cr nanocomposites, with a focus on extracting and comparing their DRT profiles. DRT analysis provides insights into the relaxation time distribution of electrochemical processes, enabling detailed comparison between the two materials.

## Project Structure

```
.
├── README.md                    # Project documentation
├── requirements.txt             # Python dependencies
├── data/
│   ├── z60_sr/                 # Sr nanocomposite raw EIS data
│   ├── z60_cr/                 # Cr nanocomposite raw EIS data
│   └── processed/              # Processed data and results
├── analysis/
│   ├── eis_analysis.py         # EIS data processing and visualization
│   ├── drt_analysis.py         # DRT calculation and comparison
│   └── comparison.py           # Comparative analysis between samples
├── notebooks/
│   └── drt_comparison.ipynb    # Interactive analysis notebook
└── results/
    ├── plots/                  # Generated figures and plots
    └── reports/                # Analysis reports
```

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip or conda for package management

### Installation

1. Clone the repository:
```bash
git clone https://github.com/GhulamDastgirHarl/EIS-DRT-caomparison.git
cd EIS-DRT-caomparison
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Data Format

Place your z60 EIS data files in the respective directories:
- `data/z60_sr/` for Sr nanocomposite data
- `data/z60_cr/` for Cr nanocomposite data

### Running Analysis

```bash
# Process EIS data
python analysis/eis_analysis.py

# Calculate DRT
python analysis/drt_analysis.py

# Compare both samples
python analysis/comparison.py
```

Alternatively, use the Jupyter notebook for interactive analysis:
```bash
jupyter notebook notebooks/drt_comparison.ipynb
```

## Key Analyses

- **EIS Data Processing**: Import, validation, and visualization of raw impedance data
- **DRT Calculation**: Extract distribution of relaxation times from EIS spectra
- **Sample Comparison**: Direct comparison of DRT profiles between Sr and Cr nanocomposites
- **Visualization**: Nyquist plots, Bode plots, and DRT spectra

## Results

Generated plots and analysis results are saved to:
- Figures: `results/plots/`
- Reports: `results/reports/`

## References

DRT analysis methods and applications in electrochemistry

## Author

Ghulam Dastgir Harl

## License

MIT
