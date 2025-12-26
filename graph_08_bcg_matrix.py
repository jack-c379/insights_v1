"""
Graph 8: BCG Strategic Matrix
Theme: Competition
Insight: Know your quadrant—target STARS and QUESTION MARKS
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the BCG Strategic Matrix graph.
    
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
    
    # Calculate share
    total_fy25 = df['2024 - 2025'].sum()
    df['Share_FY25'] = (df['2024 - 2025'] / total_fy25) * 100
    
    df_sig = df[df['2024 - 2025'] >= 100].copy()
    
    # Define quadrants based on median values
    median_share = df_sig['Share_FY25'].median()
    median_growth = df_sig['CAGR_5yr'].median()
    
    def assign_quadrant(row):
        if row['Share_FY25'] >= median_share and row['CAGR_5yr'] >= median_growth:
            return 'STARS ⭐'
        elif row['Share_FY25'] < median_share and row['CAGR_5yr'] >= median_growth:
            return 'QUESTION MARKS ❓'
        elif row['Share_FY25'] >= median_share and row['CAGR_5yr'] < median_growth:
            return 'CASH COWS 🐄'
        else:
            return 'DOGS 🐕'
    
    df_sig['Quadrant'] = df_sig.apply(assign_quadrant, axis=1)
    
    quad_colors = {
        'STARS ⭐': '#3fb950',
        'QUESTION MARKS ❓': '#f0883e',
        'CASH COWS 🐄': '#58a6ff',
        'DOGS 🐕': '#f85149'
    }
    
    # Create figure
    fig, ax = plt.subplots(figsize=(18, 14))
    
    df_sig['Size'] = np.sqrt(df_sig['2024 - 2025']) * 5
    
    for quad in df_sig['Quadrant'].unique():
        mask = df_sig['Quadrant'] == quad
        ax.scatter(df_sig[mask]['Share_FY25'], df_sig[mask]['CAGR_5yr'],
                  s=df_sig[mask]['Size'], c=quad_colors[quad],
                  alpha=0.7, edgecolors='white', linewidth=1, label=quad)
    
    # Draw quadrant lines
    ax.axhline(y=median_growth, color='white', linestyle='--', linewidth=1.5, alpha=0.7)
    ax.axvline(x=median_share, color='white', linestyle='--', linewidth=1.5, alpha=0.7)
    
    # Label key sectors
    for idx, row in df_sig.nlargest(15, '2024 - 2025').iterrows():
        ax.annotate(f"HS{row['HSCode']}", (row['Share_FY25'], row['CAGR_5yr']),
                   fontsize=9, color='white', fontweight='bold', xytext=(5, 5), textcoords='offset points')
    
    # Quadrant labels
    ax.text(0.75, 0.95, 'STARS ⭐\nHigh Share + High Growth\n→ INVEST', transform=ax.transAxes,
            fontsize=11, color='#3fb950', fontweight='bold', ha='center')
    ax.text(0.25, 0.95, 'QUESTION MARKS ❓\nLow Share + High Growth\n→ EVALUATE', transform=ax.transAxes,
            fontsize=11, color='#f0883e', fontweight='bold', ha='center')
    ax.text(0.75, 0.05, 'CASH COWS 🐄\nHigh Share + Low Growth\n→ HARVEST', transform=ax.transAxes,
            fontsize=11, color='#58a6ff', fontweight='bold', ha='center')
    ax.text(0.25, 0.05, 'DOGS 🐕\nLow Share + Low Growth\n→ DIVEST/AVOID', transform=ax.transAxes,
            fontsize=11, color='#f85149', fontweight='bold', ha='center')
    
    ax.set_xlabel('Market Share FY25 (%)', fontweight='bold', fontsize=12)
    ax.set_ylabel('5-Year CAGR (%)', fontweight='bold', fontsize=12)
    ax.set_title('BCG GROWTH-SHARE MATRIX\n(Strategic Portfolio View of India\'s Exports)', fontsize=16, fontweight='bold', pad=20)
    ax.legend(loc='lower right', facecolor='#161b22', edgecolor='#58a6ff')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_08_bcg_matrix.png')
    plt.show()

