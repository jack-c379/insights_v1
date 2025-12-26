"""
Graph 3: Top Sectors by Growth (CAGR)
Theme: The Opportunity
Insight: Growth leaders ≠ Size leaders; follow growth, not just size
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Top Sectors by Growth (CAGR) graph.
    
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
    
    # Filter significant sectors (>$100M) and get top 15 by CAGR
    df_sig = df[df['2024 - 2025'] >= 100].copy()
    top15 = df_sig.nlargest(15, 'CAGR_5yr').copy()
    top15['Label'] = 'HS ' + top15['HSCode'] + ': ' + top15['Commodity'].str[:30]
    
    # Create figure
    fig, ax = plt.subplots(figsize=(14, 10))
    
    # Color gradient based on CAGR
    colors = plt.cm.Greens(np.linspace(0.4, 0.9, len(top15)))[::-1]
    
    # Horizontal bar chart
    bars = ax.barh(range(len(top15)), top15['CAGR_5yr'], color=colors, edgecolor='white', linewidth=0.5)
    
    ax.set_yticks(range(len(top15)))
    ax.set_yticklabels(top15['Label'], fontsize=10)
    ax.invert_yaxis()
    ax.set_xlabel('5-Year CAGR (%)', fontweight='bold', fontsize=12)
    ax.set_title('TOP 15 FASTEST GROWING SECTORS (5-Year CAGR)\nGrowth Leaders in India\'s Exports', fontsize=14, fontweight='bold', pad=20)
    
    # Add value labels
    for i, (bar, cagr, val) in enumerate(zip(bars, top15['CAGR_5yr'], top15['2024 - 2025']/1000)):
        ax.text(cagr + 1, i, f'{cagr:.0f}% | ${val:.1f}B', va='center', fontsize=9, color='#3fb950')
    
    # Add average line
    avg_cagr = df_sig['CAGR_5yr'].mean()
    ax.axvline(x=avg_cagr, color='#f0883e', linestyle='--', linewidth=2, label=f'Avg CAGR: {avg_cagr:.1f}%')
    ax.legend(loc='lower right', facecolor='#161b22', edgecolor='#58a6ff')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_03_top_sectors_growth.png')
    plt.show()

