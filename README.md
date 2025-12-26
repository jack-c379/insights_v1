# 📊 India Export Analysis - Graph Code Library

## Overview

This folder contains 20 standalone Python scripts and their generated PNG images for the India Export Opportunity Analysis. Each script is self-contained and can be run independently or customized for your needs.

---

## 📁 Folder Contents

```
Graph_Code/
├── README.md                           # This file
├── graph_01_india_exports_trend.py     # Script
├── graph_01_india_exports_trend.png    # Generated image
├── graph_02_top_sectors_value.py
├── graph_02_top_sectors_value.png
├── ... (20 scripts + 20 images)
└── graph_20_quick_reference.png
```

---

## 🛠️ Requirements

### Python Dependencies
```bash
pip install pandas matplotlib numpy seaborn
```

### Minimum Python Version
- Python 3.7+

---

## 📊 Data Requirements

Each script expects a CSV file with the following columns:

| Column | Type | Description |
|--------|------|-------------|
| `HSCode` | string | 2-digit HS code (e.g., "85", "21") |
| `Commodity` | string | Sector/product name |
| `2019 - 2020` | float | Export value for FY20 |
| `2020 - 2021` | float | Export value for FY21 |
| `2021 - 2022` | float | Export value for FY22 |
| `2022 - 2023` | float | Export value for FY23 |
| `2023 - 2024` | float | Export value for FY24 |
| `2024 - 2025` | float | Export value for FY25 |
| `CAGR_5yr` | float | 5-year CAGR (%) |
| `Growth_Volatility` | float | Std dev of YoY growth |

### Sample Data Format
```csv
HSCode,Commodity,2019 - 2020,2020 - 2021,...,CAGR_5yr,Growth_Volatility
21,"MISCELLANEOUS EDIBLE PREPARATIONS",1200,1100,...,15.2,8.5
85,"ELECTRICAL MACHINERY",25000,22000,...,24.1,18.3
```

---

## 🚀 Usage

### Option 1: Run Individual Script

```bash
# Navigate to the folder
cd /path/to/Graph_Code

# Run a specific script
python graph_01_india_exports_trend.py
```

### Option 2: Import as Module

```python
from graph_19_entrepreneur_scorecard import create_graph

# Generate with custom data path
fig = create_graph(
    data_path='./my_export_data.csv',
    output_path='./output/my_scorecard.png'
)
```

### Option 3: Batch Generate All Graphs

```python
import os
import glob
import importlib.util

# Define your data path
DATA_PATH = './my_export_data.csv'
OUTPUT_DIR = './output/'

os.makedirs(OUTPUT_DIR, exist_ok=True)

for script in sorted(glob.glob('graph_*.py')):
    spec = importlib.util.spec_from_file_location("module", script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    
    output_name = script.replace('.py', '.png')
    output_path = os.path.join(OUTPUT_DIR, output_name)
    
    module.create_graph(data_path=DATA_PATH, output_path=output_path)
    print(f"Generated: {output_name}")
```

---

## 📋 Graph Index

| # | File | Theme | Key Insight |
|---|------|-------|-------------|
| 1 | `graph_01_india_exports_trend` | Opportunity | Total market size & growth trend |
| 2 | `graph_02_top_sectors_value` | Opportunity | Largest sectors by export value |
| 3 | `graph_03_top_sectors_growth` | Opportunity | Fastest growing sectors (CAGR) |
| 4 | `graph_04_sunrise_sunset` | Opportunity | Rising vs declining sectors |
| 5 | `graph_05_volatility_analysis` | Risk | Risk/volatility by sector |
| 6 | `graph_06_complete_cagr_ranking` | Growth | Full sector ranking by growth |
| 7 | `graph_07_sweet_spot_scoring` | Decision | Multi-factor composite scoring |
| 8 | `graph_08_bcg_matrix` | Competition | BCG strategic portfolio view |
| 9 | `graph_09_growth_decomposition` | Growth | Growth contribution by category |
| 10 | `graph_10_risk_return_portfolio` | Risk | Risk vs Return scatter plot |
| 11 | `graph_11_entry_barrier_matrix` | Entry | Entry difficulty vs opportunity |
| 12 | `graph_12_golden_zone_sectors` | Entry | Best accessible high-growth sectors |
| 13 | `graph_13_stage_wise_sectors` | Entry | Sectors by entrepreneur stage |
| 14 | `graph_14_momentum_matrix` | Timing | Accelerating vs decelerating |
| 15 | `graph_15_accelerating_sectors` | Timing | Sectors with rising momentum |
| 16 | `graph_16_timing_dashboard` | Timing | Entry timing signals |
| 17 | `graph_17_blue_ocean_strategy` | Competition | Blue vs Red ocean mapping |
| 18 | `graph_18_competitive_intensity` | Competition | Least competitive sectors |
| 19 | `graph_19_entrepreneur_scorecard` | Decision | Final multi-factor ranking |
| 20 | `graph_20_quick_reference` | Decision | Top 10 action card |

---

## 🎨 Customization

### Changing the Visual Theme

Each script uses a dark theme by default. To customize, modify these lines:

```python
# At the top of each script
plt.rcParams['figure.facecolor'] = '#0d1117'  # Background
plt.rcParams['axes.facecolor'] = '#161b22'    # Plot area
plt.rcParams['text.color'] = '#c9d1d9'        # Text color
plt.rcParams['axes.edgecolor'] = '#58a6ff'    # Border color
```

### Light Theme Example

```python
plt.rcParams['figure.facecolor'] = '#ffffff'
plt.rcParams['axes.facecolor'] = '#f5f5f5'
plt.rcParams['text.color'] = '#333333'
plt.rcParams['axes.edgecolor'] = '#cccccc'
```

### Changing Output Resolution

```python
plt.savefig(output_path, dpi=300, ...)  # Higher DPI for print
plt.savefig(output_path, dpi=72, ...)   # Lower DPI for web
```

---

## 🔌 Integration Examples

### Flask Web App

```python
from flask import Flask, send_file
import io
from graph_19_entrepreneur_scorecard import create_graph

app = Flask(__name__)

@app.route('/api/scorecard')
def get_scorecard():
    fig = create_graph(data_path='./data/exports.csv')
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=150, facecolor='#0d1117')
    buf.seek(0)
    return send_file(buf, mimetype='image/png')
```

### React Frontend (via API)

```javascript
// Fetch from your Python backend
const response = await fetch('/api/scorecard');
const blob = await response.blob();
const imageUrl = URL.createObjectURL(blob);
// Use imageUrl in <img src={imageUrl} />
```

### Jupyter Notebook

```python
from graph_01_india_exports_trend import create_graph
import matplotlib.pyplot as plt

fig = create_graph(data_path='./exports.csv')
plt.show()
```

---

## 📁 Creating Your Own Data File

If you have raw TradeStat Excel files, you can create the required CSV:

```python
import pandas as pd
import numpy as np

# Load your data
df = pd.read_excel('your_data.xlsx', header=3)

# Calculate CAGR
df['CAGR_5yr'] = ((df['2024 - 2025'] / df['2019 - 2020']) ** (1/5) - 1) * 100

# Calculate Volatility
years = ['2019 - 2020', '2020 - 2021', '2021 - 2022', '2022 - 2023', '2023 - 2024', '2024 - 2025']
growth_rates = []
for i in range(1, len(years)):
    df[f'YoY_{i}'] = (df[years[i]] / df[years[i-1]] - 1) * 100
    growth_rates.append(f'YoY_{i}')
df['Growth_Volatility'] = df[growth_rates].std(axis=1)

# Save
df.to_csv('india_exports_analysis.csv', index=False)
```

---

## ❓ Troubleshooting

### "ModuleNotFoundError: No module named 'pandas'"
```bash
pip install pandas matplotlib numpy seaborn
```

### "FileNotFoundError: [Errno 2] No such file or directory"
- Check that your `data_path` points to a valid CSV file
- Use absolute paths for reliability

### Graphs look different from expected
- Ensure your data has all required columns
- Check that values are in the expected units (USD Million or INR Crore)

---

## 📄 License

Data sourced from TradeStat India (Ministry of Commerce & Industry).
Code provided for educational and analysis purposes.

---

## 👥 For Team Members

1. **Copy this folder** to your local machine
2. **Prepare your data** in the required CSV format
3. **Update the `data_path`** in scripts or pass as parameter
4. **Run scripts** to generate fresh graphs

For questions, refer to the main report: `INDIA_EXPORT_OPPORTUNITY_REPORT.md`
