"""
Graph 6: Complete CAGR Ranking
Theme: Growth Drivers
Insight: See the full picture—avoid sectors at the bottom
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Complete CAGR Ranking graph.
    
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
    
    # Filter and rank
    df_ranked = df[df['2024 - 2025'] >= 100].copy()
    df_ranked = df_ranked.sort_values('CAGR_5yr', ascending=True)
    df_ranked['Label'] = 'HS ' + df_ranked['HSCode'] + ': ' + df_ranked['Commodity'].str[:35]
    
    # Color based on CAGR
    def get_color(cagr):
        if cagr > 15: return '#3fb950'
        elif cagr > 5: return '#58a6ff'
        elif cagr > 0: return '#f0883e'
        else: return '#f85149'
    
    df_ranked['Color'] = df_ranked['CAGR_5yr'].apply(get_color)
    
    # Create figure
    fig, ax = plt.subplots(figsize=(16, 20))
    
    bars = ax.barh(range(len(df_ranked)), df_ranked['CAGR_5yr'], color=df_ranked['Color'], edgecolor='white', linewidth=0.3, height=0.8)
    
    ax.set_yticks(range(len(df_ranked)))
    ax.set_yticklabels(df_ranked['Label'], fontsize=6)
    ax.axvline(x=0, color='white', linewidth=1)
    ax.set_xlabel('5-Year CAGR (%)', fontweight='bold')
    ax.set_title('COMPLETE CAGR RANKING\n(All sectors with >$100M exports)', fontsize=14, fontweight='bold', pad=20)
    
    # Legend
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='#3fb950', label='> 15% CAGR (Hot)'),
        Patch(facecolor='#58a6ff', label='5-15% CAGR (Growing)'),
        Patch(facecolor='#f0883e', label='0-5% CAGR (Stable)'),
        Patch(facecolor='#f85149', label='< 0% CAGR (Declining)')
    ]
    ax.legend(handles=legend_elements, loc='lower right', facecolor='#161b22', edgecolor='#58a6ff')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_06_complete_cagr_ranking.png')
    plt.show()

