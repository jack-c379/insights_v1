"""
Graph 14: Momentum Matrix
Theme: The Timing
Insight: Above diagonal = Accelerating (enter NOW)
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Momentum Matrix graph.
    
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
    
    # Calculate momentum metrics
    df_sig['Recent_Growth'] = ((df_sig['2024 - 2025'] / df_sig['2022 - 2023'].replace(0, np.nan)) ** 0.5 - 1) * 100
    df_sig['Recent_Growth'] = df_sig['Recent_Growth'].fillna(0)
    df_sig['Long_Term_Growth'] = df_sig['CAGR_5yr']
    df_sig['Momentum_Delta'] = df_sig['Recent_Growth'] - df_sig['Long_Term_Growth']
    
    # Classify momentum
    def momentum_class(row):
        if row['Momentum_Delta'] > 5 and row['Recent_Growth'] > 10:
            return '🚀 ACCELERATING\n(Getting faster)'
        elif row['Momentum_Delta'] < -5 and row['Long_Term_Growth'] > 5:
            return '⏸️ DECELERATING\n(Slowing down)'
        elif row['Recent_Growth'] > 10 and row['Long_Term_Growth'] > 10:
            return '🔥 SUSTAINED HOT\n(Consistently strong)'
        elif row['Recent_Growth'] < 0 and row['Long_Term_Growth'] < 0:
            return '❄️ COLD\n(Declining)'
        else:
            return '➡️ STEADY\n(Moderate growth)'
    
    df_sig['Momentum_Class'] = df_sig.apply(momentum_class, axis=1)
    
    momentum_colors = {
        '🚀 ACCELERATING\n(Getting faster)': '#3fb950',
        '⏸️ DECELERATING\n(Slowing down)': '#f0883e',
        '🔥 SUSTAINED HOT\n(Consistently strong)': '#ff7b72',
        '❄️ COLD\n(Declining)': '#8b949e',
        '➡️ STEADY\n(Moderate growth)': '#58a6ff'
    }
    
    # Create figure
    fig, ax = plt.subplots(figsize=(18, 14))
    
    sizes = df_sig['2024 - 2025']/50
    
    for mom_class in df_sig['Momentum_Class'].unique():
        mask = df_sig['Momentum_Class'] == mom_class
        ax.scatter(df_sig[mask]['Long_Term_Growth'], df_sig[mask]['Recent_Growth'],
                  s=sizes[mask], c=momentum_colors.get(mom_class, '#8b949e'),
                  alpha=0.7, edgecolors='white', linewidth=1, label=mom_class)
    
    # Add diagonal line (no acceleration)
    ax.plot([-20, 50], [-20, 50], '--', color='white', alpha=0.5, label='No Acceleration Line')
    
    # Highlight key zones
    ax.axhline(y=0, color='#f85149', linestyle='-', alpha=0.3)
    ax.axvline(x=0, color='#f85149', linestyle='-', alpha=0.3)
    
    # Label accelerating sectors
    accelerating = df_sig[df_sig['Momentum_Class'].str.contains('ACCELERATING')].nlargest(10, 'Momentum_Delta')
    for idx, row in accelerating.iterrows():
        ax.annotate(f"HS{row['HSCode']}", (row['Long_Term_Growth'], row['Recent_Growth']),
                   fontsize=9, color='#3fb950', fontweight='bold', xytext=(5, 5), textcoords='offset points')
    
    ax.set_xlabel('Long-Term Growth (5-Year CAGR %)', fontweight='bold', fontsize=12)
    ax.set_ylabel('Recent Growth (2-Year CAGR %)', fontweight='bold', fontsize=12)
    ax.set_title('MOMENTUM MATRIX\n(Above diagonal = Accelerating | Below = Decelerating)', fontsize=16, fontweight='bold', pad=20)
    ax.legend(loc='lower right', facecolor='#161b22', edgecolor='#58a6ff')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_14_momentum_matrix.png')
    plt.show()

