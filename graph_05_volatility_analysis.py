"""
Graph 5: Volatility Analysis
Theme: The Risk
Insight: Fuels swing 30%+; Pharma is stable—predictability matters
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Volatility Analysis graph.
    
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
    
    # Filter significant sectors
    df_sig = df[df['2024 - 2025'] >= 500].copy()
    df_sig = df_sig.sort_values('Growth_Volatility', ascending=False)
    df_sig['Label'] = 'HS ' + df_sig['HSCode'] + ': ' + df_sig['Commodity'].str[:25]
    
    # Create figure
    fig, ax = plt.subplots(figsize=(16, 12))
    
    # Color based on volatility level
    def get_color(vol):
        if vol > 25: return '#f85149'  # High risk
        elif vol > 15: return '#f0883e'  # Medium risk
        else: return '#3fb950'  # Low risk
    
    colors = [get_color(v) for v in df_sig['Growth_Volatility']]
    
    bars = ax.barh(range(len(df_sig)), df_sig['Growth_Volatility'], color=colors, edgecolor='white', linewidth=0.5)
    
    ax.set_yticks(range(len(df_sig)))
    ax.set_yticklabels(df_sig['Label'], fontsize=9)
    ax.invert_yaxis()
    ax.set_xlabel('Growth Volatility (Std Dev of YoY Growth %)', fontweight='bold', fontsize=12)
    ax.set_title('VOLATILITY ANALYSIS BY SECTOR\n(Higher = More Unpredictable)', fontsize=14, fontweight='bold', pad=20)
    
    # Add risk zones
    ax.axvline(x=15, color='#f0883e', linestyle='--', alpha=0.7, linewidth=2)
    ax.axvline(x=25, color='#f85149', linestyle='--', alpha=0.7, linewidth=2)
    
    ax.text(12, len(df_sig)-1, '🟢 LOW RISK', fontsize=10, color='#3fb950', fontweight='bold')
    ax.text(18, len(df_sig)-1, '🟡 MEDIUM', fontsize=10, color='#f0883e', fontweight='bold')
    ax.text(28, len(df_sig)-1, '🔴 HIGH RISK', fontsize=10, color='#f85149', fontweight='bold')
    
    # Add value labels
    for i, (vol, cagr) in enumerate(zip(df_sig['Growth_Volatility'], df_sig['CAGR_5yr'])):
        if not pd.isna(vol):
            ax.text(vol + 0.5, i, f'{vol:.0f}% vol | {cagr:.0f}% CAGR', va='center', fontsize=8, color='#c9d1d9')
    
    # Legend
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='#3fb950', label='Low Risk (<15%)'),
        Patch(facecolor='#f0883e', label='Medium Risk (15-25%)'),
        Patch(facecolor='#f85149', label='High Risk (>25%)')
    ]
    ax.legend(handles=legend_elements, loc='lower right', facecolor='#161b22', edgecolor='#58a6ff')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_05_volatility_analysis.png')
    plt.show()

