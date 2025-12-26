"""
Graph 9: Growth Decomposition
Theme: Growth Drivers
Insight: Electronics/Machinery drove 45% of total growth—structural winners
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Growth Decomposition graph.
    
    Args:
        data_path: Path to the CSV file with export data
        output_path: Path to save the graph (optional)
    
    Returns:
        matplotlib figure object
    """
    # Set style
    plt.style.use('seaborn-v0_8-whitegrid')
    plt.rcParams['figure.facecolor'] = '#0d1117'
    plt.rcParams['axes.facecolor'] = '#161b22'
    plt.rcParams['axes.edgecolor'] = '#58a6ff'
    plt.rcParams['axes.labelcolor'] = '#c9d1d9'
    plt.rcParams['text.color'] = '#c9d1d9'
    plt.rcParams['xtick.color'] = '#c9d1d9'
    plt.rcParams['ytick.color'] = '#c9d1d9'
    plt.rcParams['grid.color'] = '#21262d'
    plt.rcParams['font.size'] = 10
    
    # Load data
    df = pd.read_csv(data_path)
    df['HSCode'] = df['HSCode'].astype(str)
    
    # Categorize sectors
    def categorize(hs):
        hs = str(hs)
        if hs in ['27', '26']: return 'Fuels & Mining'
        elif hs in ['71', '72', '73', '74', '75', '76', '78', '79', '80', '81', '82', '83']: return 'Metals & Gems'
        elif hs in ['84', '85', '86', '87', '88', '89', '90', '91']: return 'Machinery & Electronics'
        elif hs in ['28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38']: return 'Chemicals & Pharma'
        elif hs in ['50', '51', '52', '53', '54', '55', '56', '57', '58', '59', '60', '61', '62', '63']: return 'Textiles & Apparel'
        elif hs in ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24']: return 'Agriculture & Food'
        else: return 'Others'
    
    df['Category'] = df['HSCode'].apply(categorize)
    
    # Calculate growth by category
    cat_growth = df.groupby('Category').agg({
        '2019 - 2020': 'sum',
        '2024 - 2025': 'sum'
    })
    cat_growth['Growth'] = cat_growth['2024 - 2025'] - cat_growth['2019 - 2020']
    cat_growth = cat_growth.sort_values('Growth', ascending=True)
    cat_growth['Growth_B'] = cat_growth['Growth'] / 1000
    
    total_growth = cat_growth['Growth_B'].sum()
    
    # Create figure
    fig, ax = plt.subplots(figsize=(16, 10))
    
    colors_growth = ['#f85149' if g < 0 else '#3fb950' for g in cat_growth['Growth_B']]
    bars = ax.barh(range(len(cat_growth)), cat_growth['Growth_B'], color=colors_growth, edgecolor='white')
    
    ax.set_yticks(range(len(cat_growth)))
    ax.set_yticklabels(cat_growth.index, fontsize=11)
    ax.axvline(x=0, color='white', linewidth=1)
    ax.set_xlabel('Absolute Growth FY20→FY25 ($ Billion)', fontweight='bold', fontsize=12)
    ax.set_title(f'EXPORT GROWTH DECOMPOSITION\n(Which sectors drove the ${total_growth:.0f}B total growth?)', fontsize=14, fontweight='bold', pad=20)
    
    for bar, growth, pct in zip(bars, cat_growth['Growth_B'], (cat_growth['Growth_B']/total_growth*100)):
        x_pos = growth + 2 if growth > 0 else growth - 2
        ha = 'left' if growth > 0 else 'right'
        color = '#3fb950' if growth > 0 else '#f85149'
        ax.text(x_pos, bar.get_y() + bar.get_height()/2, f'${growth:.0f}B ({pct:.1f}%)', 
                va='center', ha=ha, fontsize=10, color=color, fontweight='bold')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_09_growth_decomposition.png')
    plt.show()

