"""
Graph 19: Entrepreneur Scorecard
Theme: The Decision
Insight: HS21 (77), HS20 (69), HS24 (68) are TOP 3
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Entrepreneur Scorecard graph.
    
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
    
    # Calculate Recent Growth (2-year CAGR)
    df_sig['Recent_Growth'] = ((df_sig['2024 - 2025'] / df_sig['2022 - 2023'].replace(0, np.nan)) ** 0.5 - 1) * 100
    df_sig['Recent_Growth'] = df_sig['Recent_Growth'].fillna(0)
    df_sig['Momentum_Delta'] = df_sig['Recent_Growth'] - df_sig['CAGR_5yr']
    
    # 1. Growth Score (0-25)
    df_sig['Growth_Score'] = df_sig['CAGR_5yr'].clip(-10, 30).apply(lambda x: (x + 10) / 40 * 25)
    
    # 2. Accessibility Score (0-25)
    def accessibility_score(row):
        val = row['2024 - 2025']
        if 1000 <= val <= 5000: size_score = 15
        elif 500 <= val < 1000: size_score = 12
        elif 5000 < val <= 10000: size_score = 10
        elif 100 <= val < 500: size_score = 8
        else: size_score = 5
        
        hs = str(row['HSCode'])
        if hs in ['01', '02', '03', '04', '07', '08', '09', '10', '20', '21']: expertise = 10
        elif hs in ['28', '29', '30', '31', '84', '85', '90']: expertise = 3
        else: expertise = 7
        
        return size_score + expertise
    
    df_sig['Accessibility_Score'] = df_sig.apply(accessibility_score, axis=1)
    
    # 3. Stability Score (0-25)
    df_sig['Stability_Score'] = df_sig['Growth_Volatility'].fillna(20).apply(lambda x: max(0, 25 - x))
    
    # 4. Timing Score (0-25)
    df_sig['Timing_Score'] = df_sig['Momentum_Delta'].clip(-15, 15).apply(lambda x: (x + 15) / 30 * 25)
    
    # Total Score
    df_sig['Entrepreneur_Score'] = (df_sig['Growth_Score'] + df_sig['Accessibility_Score'] + 
                                     df_sig['Stability_Score'] + df_sig['Timing_Score'])
    
    # Top 20
    top20 = df_sig.nlargest(20, 'Entrepreneur_Score')
    top20['Label'] = 'HS ' + top20['HSCode'] + ': ' + top20['Commodity'].str[:30]
    
    # Create figure
    fig, ax = plt.subplots(figsize=(18, 14))
    
    x = np.arange(len(top20))
    width = 0.7
    
    ax.barh(x, top20['Growth_Score'], label='Growth (25pts)', color='#3fb950', edgecolor='white', height=width)
    ax.barh(x, top20['Accessibility_Score'], left=top20['Growth_Score'], label='Accessibility (25pts)', color='#58a6ff', edgecolor='white', height=width)
    ax.barh(x, top20['Stability_Score'], left=top20['Growth_Score']+top20['Accessibility_Score'], label='Stability (25pts)', color='#f0883e', edgecolor='white', height=width)
    ax.barh(x, top20['Timing_Score'], left=top20['Growth_Score']+top20['Accessibility_Score']+top20['Stability_Score'], label='Timing (25pts)', color='#a371f7', edgecolor='white', height=width)
    
    ax.set_yticks(x)
    ax.set_yticklabels(top20['Label'], fontsize=10)
    ax.invert_yaxis()
    ax.set_xlabel('Entrepreneur Score (Max 100)', fontweight='bold', fontsize=12)
    ax.set_title('🏆 FINAL ENTREPRENEUR SCORECARD\n(Multi-Factor Ranking for First-Time Exporters)', fontsize=16, fontweight='bold', pad=20)
    ax.legend(loc='lower right', facecolor='#161b22', edgecolor='#58a6ff')
    
    # Add total scores
    for i, (score, val) in enumerate(zip(top20['Entrepreneur_Score'], top20['2024 - 2025']/1000)):
        ax.text(score + 1, i, f'Total: {score:.0f} | ${val:.1f}B', va='center', fontsize=9, color='#c9d1d9', fontweight='bold')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_19_entrepreneur_scorecard.png')
    plt.show()

