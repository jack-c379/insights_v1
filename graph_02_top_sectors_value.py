"""
Graph 2: Top Sectors by Absolute Value
Theme: The Opportunity
Insight: Top 10 sectors account for ~65% of all exports
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Top Sectors by Value graph.
    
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
    
    # Get top 15 sectors by FY25 value
    top15 = df.nlargest(15, '2024 - 2025').copy()
    top15['Label'] = 'HS ' + top15['HSCode'] + ': ' + top15['Commodity'].str[:30]
    top15['Value_B'] = top15['2024 - 2025'] / 1000  # Convert to Billions
    
    # Create figure
    fig, ax = plt.subplots(figsize=(14, 10))
    
    # Color gradient based on value
    colors = plt.cm.Blues(np.linspace(0.4, 0.9, len(top15)))[::-1]
    
    # Horizontal bar chart
    bars = ax.barh(range(len(top15)), top15['Value_B'], color=colors, edgecolor='white', linewidth=0.5)
    
    ax.set_yticks(range(len(top15)))
    ax.set_yticklabels(top15['Label'], fontsize=10)
    ax.invert_yaxis()
    ax.set_xlabel('Export Value FY25 ($ Billion)', fontweight='bold', fontsize=12)
    ax.set_title('TOP 15 EXPORT SECTORS BY VALUE (FY 2024-25)\nLargest Contributors to India\'s Exports', fontsize=14, fontweight='bold', pad=20)
    
    # Add value labels
    for i, (bar, val, cagr) in enumerate(zip(bars, top15['Value_B'], top15['CAGR_5yr'])):
        cagr_color = '#3fb950' if cagr > 5 else '#f85149' if cagr < 0 else '#f0883e'
        ax.text(val + 0.5, i, f'${val:.1f}B | CAGR: {cagr:.0f}%', va='center', fontsize=9, color=cagr_color)
    
    # Add total
    total = top15['Value_B'].sum()
    ax.text(0.98, 0.02, f'Top 15 Total: ${total:.0f}B', transform=ax.transAxes, fontsize=12, ha='right', fontweight='bold', color='#58a6ff',
            bbox=dict(boxstyle='round', facecolor='#21262d', edgecolor='#58a6ff'))
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_02_top_sectors_value.png')
    plt.show()

