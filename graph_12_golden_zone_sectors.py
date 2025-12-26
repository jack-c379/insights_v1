"""
Graph 12: Golden Zone Sectors
Theme: Your Entry Point
Insight: HS21, HS20, HS24, HS19 are top Golden Zone picks
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Golden Zone Sectors graph.
    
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
    
    # Filter golden zone: Low difficulty + Good growth
    golden = df_sig[(df_sig['Entry_Difficulty'] < 55) & (df_sig['CAGR_5yr'] > 5)].copy()
    golden = golden.sort_values('Opportunity_Score', ascending=False).head(15)
    golden['Label'] = 'HS ' + golden['HSCode'] + ': ' + golden['Commodity'].str[:35]
    
    # Create figure
    fig, ax = plt.subplots(figsize=(16, 12))
    
    colors = plt.cm.Greens(np.linspace(0.4, 0.9, len(golden)))[::-1]
    bars = ax.barh(range(len(golden)), golden['Opportunity_Score'], color=colors, edgecolor='white')
    
    ax.set_yticks(range(len(golden)))
    ax.set_yticklabels(golden['Label'], fontsize=10)
    ax.invert_yaxis()
    ax.set_xlabel('Opportunity Score (Growth + Accessibility)', fontweight='bold')
    ax.set_title('🎯 TOP GOLDEN ZONE SECTORS\n(Best Entry Points for First-Time Exporters)', fontsize=14, fontweight='bold', pad=20)
    
    # Add annotations
    for i, (score, cagr, diff, val) in enumerate(zip(golden['Opportunity_Score'], golden['CAGR_5yr'], 
                                                       golden['Entry_Difficulty'], golden['2024 - 2025']/1000)):
        ax.text(score + 1, i, f'CAGR: {cagr:.0f}% | Difficulty: {diff:.0f} | ${val:.1f}B', 
                va='center', fontsize=9, color='#c9d1d9')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_12_golden_zone_sectors.png')
    plt.show()

