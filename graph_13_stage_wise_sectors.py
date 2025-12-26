"""
Graph 13: Stage-Wise Sectors
Theme: Your Entry Point
Insight: ~15 sectors for STARTERS; match your stage to right sector
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Stage-Wise Sectors graph.
    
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
    
    # Categorize by entrepreneur stage
    def stage_category(row):
        if row['Entry_Difficulty'] < 45 and row['2024 - 2025'] < 3000 and row['CAGR_5yr'] > 5:
            return '🚀 STARTER\n(Low capital, Easy entry)'
        elif row['Entry_Difficulty'] < 55 and row['2024 - 2025'] >= 3000 and row['CAGR_5yr'] > 5:
            return '📈 SCALE-UP\n(After initial success)'
        elif row['Entry_Difficulty'] >= 55 and row['CAGR_5yr'] > 10:
            return '🏢 ENTERPRISE\n(Need big resources)'
        else:
            return '⚠️ CAUTION\n(Not recommended now)'
    
    df_sig['Stage'] = df_sig.apply(stage_category, axis=1)
    
    stage_summary = df_sig.groupby('Stage').agg({
        'HSCode': 'count',
        '2024 - 2025': 'sum',
        'CAGR_5yr': 'mean',
        'Entry_Difficulty': 'mean'
    }).rename(columns={'HSCode': 'Count'})
    
    stage_colors = {'🚀 STARTER\n(Low capital, Easy entry)': '#3fb950',
                    '📈 SCALE-UP\n(After initial success)': '#58a6ff',
                    '🏢 ENTERPRISE\n(Need big resources)': '#f0883e',
                    '⚠️ CAUTION\n(Not recommended now)': '#f85149'}
    
    # Create figure
    fig, ax = plt.subplots(figsize=(16, 12))
    
    x = np.arange(len(stage_summary))
    colors = [stage_colors.get(s, '#8b949e') for s in stage_summary.index]
    bars = ax.bar(x, stage_summary['Count'], color=colors, edgecolor='white', width=0.6)
    
    ax.set_xticks(x)
    ax.set_xticklabels(stage_summary.index, fontsize=10)
    ax.set_ylabel('Number of Sectors', fontweight='bold', fontsize=12)
    ax.set_title('SECTORS BY ENTREPRENEUR STAGE\n(Match your stage to the right sectors)', fontsize=14, fontweight='bold', pad=20)
    
    # Add annotations
    for bar, (count, val, cagr, diff) in zip(bars, zip(stage_summary['Count'], stage_summary['2024 - 2025']/1000, 
                                                        stage_summary['CAGR_5yr'], stage_summary['Entry_Difficulty'])):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f'{count} sectors\n${val:.0f}B total\nAvg CAGR: {cagr:.0f}%',
                ha='center', fontsize=9, color='#c9d1d9')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_13_stage_wise_sectors.png')
    plt.show()

