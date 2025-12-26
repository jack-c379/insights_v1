"""
Graph 11: Entry Barrier Matrix
Theme: Your Entry Point
Insight: GOLDEN ZONE (top-left) = Low barrier + High growth
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Entry Barrier Matrix graph.
    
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
    
    # Calculate Entry Difficulty Score
    def calculate_entry_difficulty(row):
        val = row['2024 - 2025']
        if val > 20000: capital_score = 25
        elif val > 10000: capital_score = 20
        elif val > 5000: capital_score = 15
        elif val > 1000: capital_score = 10
        else: capital_score = 5
        
        vol = row['Growth_Volatility'] if pd.notna(row['Growth_Volatility']) else 20
        vol_score = min(25, vol)
        
        total_fy25 = df['2024 - 2025'].sum()
        share = (row['2024 - 2025'] / total_fy25) * 100
        if share > 10: comp_score = 25
        elif share > 5: comp_score = 20
        elif share > 2: comp_score = 15
        elif share > 1: comp_score = 10
        else: comp_score = 5
        
        hs = str(row['HSCode'])
        if hs in ['84', '85', '86', '87', '88', '89', '90']: expertise_score = 22
        elif hs in ['28', '29', '30', '31']: expertise_score = 20
        elif hs in ['71', '72', '73']: expertise_score = 18
        elif hs in ['01', '02', '03', '04', '07', '08', '09', '10']: expertise_score = 8
        else: expertise_score = 12
        
        return capital_score + vol_score + comp_score + expertise_score
    
    df_sig['Entry_Difficulty'] = df_sig.apply(calculate_entry_difficulty, axis=1)
    df_sig['Opportunity_Score'] = df_sig['CAGR_5yr'].clip(0, 30) * 2 + (100 - df_sig['Entry_Difficulty']) * 0.5
    
    # Create figure
    fig, ax = plt.subplots(figsize=(18, 14))
    
    sizes = np.sqrt(df_sig['2024 - 2025']) * 3
    
    scatter = ax.scatter(df_sig['Entry_Difficulty'], df_sig['CAGR_5yr'],
                        s=sizes, c=df_sig['Opportunity_Score'], cmap='RdYlGn',
                        alpha=0.7, edgecolors='white', linewidth=1)
    
    # Mark quadrants
    ax.axhline(y=10, color='#58a6ff', linestyle='--', alpha=0.5)
    ax.axvline(x=50, color='#58a6ff', linestyle='--', alpha=0.5)
    
    # Quadrant labels
    ax.text(0.15, 0.95, '🎯 GOLDEN ZONE\nLow Barrier + High Growth\n→ BEST FOR NEW EXPORTERS', 
            transform=ax.transAxes, fontsize=11, color='#3fb950', fontweight='bold', va='top')
    ax.text(0.85, 0.95, '⚔️ COMPETITIVE ZONE\nHigh Barrier + High Growth\n→ NEED RESOURCES', 
            transform=ax.transAxes, fontsize=11, color='#f0883e', fontweight='bold', va='top', ha='right')
    ax.text(0.15, 0.05, '🐌 COMFORT ZONE\nLow Barrier + Low Growth\n→ SAFE BUT SLOW', 
            transform=ax.transAxes, fontsize=11, color='#58a6ff', fontweight='bold')
    ax.text(0.85, 0.05, '🚫 AVOID ZONE\nHigh Barrier + Low Growth\n→ NOT RECOMMENDED', 
            transform=ax.transAxes, fontsize=11, color='#f85149', fontweight='bold', ha='right')
    
    # Label golden zone sectors
    golden_zone = df_sig[(df_sig['Entry_Difficulty'] < 50) & (df_sig['CAGR_5yr'] > 10)]
    for idx, row in golden_zone.iterrows():
        ax.annotate(f"HS{row['HSCode']}", (row['Entry_Difficulty'], row['CAGR_5yr']),
                   fontsize=9, color='#3fb950', fontweight='bold', xytext=(5, 5), textcoords='offset points')
    
    ax.set_xlabel('Entry Difficulty Score (Lower = Easier to Enter)', fontweight='bold', fontsize=12)
    ax.set_ylabel('5-Year CAGR (%)', fontweight='bold', fontsize=12)
    ax.set_title('ENTRY BARRIER vs GROWTH OPPORTUNITY\n🎯 Find the Golden Zone for First-Time Exporters', fontsize=16, fontweight='bold', pad=20)
    
    cbar = plt.colorbar(scatter, ax=ax, shrink=0.8)
    cbar.set_label('Opportunity Score (Higher = Better)', color='#c9d1d9')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_11_entry_barrier_matrix.png')
    plt.show()

