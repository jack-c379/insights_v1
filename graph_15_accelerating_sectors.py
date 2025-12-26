"""
Graph 15: Accelerating Sectors
Theme: The Timing
Insight: Tobacco +21pp, Aircraft +25pp—momentum is your friend
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Accelerating Sectors graph.
    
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
    
    df_sig = df[df['2024 - 2025'] >= 100].copy()
    
    # Calculate momentum
    df_sig['Recent_Growth'] = ((df_sig['2024 - 2025'] / df_sig['2022 - 2023'].replace(0, np.nan)) ** 0.5 - 1) * 100
    df_sig['Recent_Growth'] = df_sig['Recent_Growth'].fillna(0)
    df_sig['Momentum_Delta'] = df_sig['Recent_Growth'] - df_sig['CAGR_5yr']
    
    # Get top accelerating
    accelerating_all = df_sig[df_sig['Momentum_Delta'] > 3].sort_values('Momentum_Delta', ascending=False).head(15)
    accelerating_all['Label'] = 'HS ' + accelerating_all['HSCode'] + ': ' + accelerating_all['Commodity'].str[:30]
    
    # Create figure
    fig, ax = plt.subplots(figsize=(16, 12))
    
    colors = plt.cm.Greens(np.linspace(0.4, 0.9, len(accelerating_all)))[::-1]
    bars = ax.barh(range(len(accelerating_all)), accelerating_all['Momentum_Delta'], color=colors, edgecolor='white')
    
    ax.set_yticks(range(len(accelerating_all)))
    ax.set_yticklabels(accelerating_all['Label'], fontsize=9)
    ax.invert_yaxis()
    ax.set_xlabel('Momentum Delta (Recent CAGR - Long-term CAGR)', fontweight='bold')
    ax.set_title('🚀 ACCELERATING SECTORS\n(Growth is SPEEDING UP - Best time to enter!)', fontsize=14, fontweight='bold', pad=20)
    ax.axvline(x=0, color='white', linewidth=1)
    
    for i, (delta, recent, long) in enumerate(zip(accelerating_all['Momentum_Delta'], 
                                                   accelerating_all['Recent_Growth'], 
                                                   accelerating_all['CAGR_5yr'])):
        ax.text(delta + 0.5, i, f'+{delta:.1f}pp | Recent: {recent:.0f}% | Long: {long:.0f}%', 
                va='center', fontsize=8, color='#c9d1d9')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_15_accelerating_sectors.png')
    plt.show()

