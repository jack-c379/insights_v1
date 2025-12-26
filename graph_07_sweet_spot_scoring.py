"""
Graph 7: Sweet Spot Scoring (Multi-Factor)
Theme: The Decision
Insight: Balanced scoring across Growth+Stability+Size+Momentum
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Sweet Spot Scoring graph.
    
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
    
    df_score = df[df['2024 - 2025'] >= 100].copy()
    
    # Calculate share metrics
    total_fy20 = df['2019 - 2020'].sum()
    total_fy25 = df['2024 - 2025'].sum()
    df_score['Share_Change'] = (df_score['2024 - 2025'] / total_fy25 * 100) - (df_score['2019 - 2020'] / total_fy20 * 100)
    
    # Calculate YoY for latest year
    df_score['YoY_24_25'] = ((df_score['2024 - 2025'] / df_score['2023 - 2024'].replace(0, np.nan)) - 1) * 100
    
    # Multi-factor scoring
    df_score['Growth_Score'] = df_score['CAGR_5yr'].clip(-10, 40).apply(lambda x: (x + 10) / 50 * 30)
    df_score['Stability_Score'] = df_score['Growth_Volatility'].apply(lambda x: max(0, 30 - x) if pd.notna(x) else 15)
    
    def size_score(val):
        if 1000 <= val <= 5000: return 20
        elif 500 <= val < 1000: return 18
        elif 5000 < val <= 10000: return 15
        elif 100 <= val < 500: return 12
        elif val > 10000: return 8
        else: return 5
    
    df_score['Size_Score'] = df_score['2024 - 2025'].apply(size_score)
    df_score['Momentum_Score'] = (df_score['Share_Change'].fillna(0).clip(-2, 2) * 5 + 10 + df_score['YoY_24_25'].fillna(0).clip(-20, 30) / 3)
    df_score['Total_Score'] = df_score['Growth_Score'] + df_score['Stability_Score'] + df_score['Size_Score'] + df_score['Momentum_Score']
    
    # Top 20 by total score
    top_sweet_spot = df_score.nlargest(20, 'Total_Score')
    top_sweet_spot['Label'] = 'HS ' + top_sweet_spot['HSCode'] + ': ' + top_sweet_spot['Commodity'].str[:30]
    
    # Create figure
    fig, ax = plt.subplots(figsize=(16, 12))
    
    x = np.arange(len(top_sweet_spot))
    width = 0.7
    
    ax.barh(x, top_sweet_spot['Growth_Score'], label='Growth', color='#3fb950', edgecolor='white', height=width)
    ax.barh(x, top_sweet_spot['Stability_Score'], left=top_sweet_spot['Growth_Score'], label='Stability', color='#58a6ff', edgecolor='white', height=width)
    ax.barh(x, top_sweet_spot['Size_Score'], left=top_sweet_spot['Growth_Score']+top_sweet_spot['Stability_Score'], label='Optimal Size', color='#f0883e', edgecolor='white', height=width)
    ax.barh(x, top_sweet_spot['Momentum_Score'], left=top_sweet_spot['Growth_Score']+top_sweet_spot['Stability_Score']+top_sweet_spot['Size_Score'], label='Momentum', color='#a371f7', edgecolor='white', height=width)
    
    ax.set_yticks(x)
    ax.set_yticklabels(top_sweet_spot['Label'], fontsize=9)
    ax.invert_yaxis()
    ax.set_xlabel('Composite Score (Max 100)', fontweight='bold')
    ax.set_title('🎯 SWEET SPOT SECTORS (Multi-Factor Scoring)\n(Growth + Stability + Optimal Size + Momentum)', fontsize=14, fontweight='bold', pad=20)
    ax.legend(loc='lower right', facecolor='#161b22', edgecolor='#58a6ff')
    
    # Add total scores
    for i, (score, val) in enumerate(zip(top_sweet_spot['Total_Score'], top_sweet_spot['2024 - 2025'])):
        ax.text(score + 1, i, f'Score: {score:.0f} | ${val/1000:.1f}B', va='center', fontsize=8, color='#c9d1d9')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_07_sweet_spot_scoring.png')
    plt.show()

