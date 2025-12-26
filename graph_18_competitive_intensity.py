"""
Graph 18: Competitive Intensity
Theme: Competition
Insight: Food preps, Organic chem have lowest intensity
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', data_path_4digit='/tmp/india_exports_4digit.csv', output_path=None):
    """
    Creates the Competitive Intensity graph.
    
    Args:
        data_path: Path to the 2-digit CSV file
        data_path_4digit: Path to the 4-digit CSV file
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
    
    try:
        df_4digit = pd.read_csv(data_path_4digit)
        df_4digit['HSCode'] = df_4digit['HSCode'].astype(str)
        df_4digit['HS_2Digit'] = df_4digit['HS_2Digit'].astype(str)
        
        # Calculate HHI at product level within each sector
        sector_hhi = []
        for hs2 in df['HSCode'].unique():
            sector_products = df_4digit[df_4digit['HS_2Digit'] == hs2]
            if len(sector_products) > 0:
                total = sector_products['2024 - 2025'].sum()
                if total > 0:
                    shares = (sector_products['2024 - 2025'] / total * 100) ** 2
                    hhi = shares.sum()
                    sector_hhi.append({
                        'HSCode': hs2,
                        'HHI': hhi,
                        'Product_Count': len(sector_products),
                        'Total_Value': total
                    })
        
        hhi_df = pd.DataFrame(sector_hhi)
        hhi_df = hhi_df.merge(df[['HSCode', 'Commodity', 'CAGR_5yr']], on='HSCode', how='left')
        hhi_df = hhi_df[hhi_df['Total_Value'] >= 500]
    except:
        # Fallback
        hhi_df = df[df['2024 - 2025'] >= 500].copy()
        hhi_df['HHI'] = hhi_df['Growth_Volatility'].fillna(20) * 100
        hhi_df['Product_Count'] = 10
        hhi_df['Total_Value'] = hhi_df['2024 - 2025']
    
    # Create comprehensive competitive score
    hhi_df['Competitive_Intensity'] = (
        hhi_df['HHI'] / 100 +
        (10 - hhi_df['Product_Count'].clip(0, 10)) * 5 +
        (20 - hhi_df['CAGR_5yr'].clip(-5, 20)) * 2
    )
    
    hhi_df_ranked = hhi_df.sort_values('Competitive_Intensity')
    least_competitive = hhi_df_ranked.head(15)
    least_competitive['Label'] = 'HS ' + least_competitive['HSCode'] + ': ' + least_competitive['Commodity'].str[:30]
    
    # Create figure
    fig, ax = plt.subplots(figsize=(16, 14))
    
    colors = plt.cm.RdYlGn_r(np.linspace(0.2, 0.8, len(least_competitive)))
    bars = ax.barh(range(len(least_competitive)), least_competitive['Competitive_Intensity'], 
                   color=colors, edgecolor='white')
    
    ax.set_yticks(range(len(least_competitive)))
    ax.set_yticklabels(least_competitive['Label'], fontsize=9)
    ax.invert_yaxis()
    ax.set_xlabel('Competitive Intensity Score (Lower = Less Competition)', fontweight='bold')
    ax.set_title('🏆 LEAST COMPETITIVE SECTORS\n(Best sectors for new exporters to avoid intense competition)', fontsize=14, fontweight='bold', pad=20)
    
    for i, (score, cagr, hhi) in enumerate(zip(least_competitive['Competitive_Intensity'], 
                                                least_competitive['CAGR_5yr'], 
                                                least_competitive['HHI'])):
        ax.text(score + 1, i, f'Score: {score:.0f} | CAGR: {cagr:.0f}% | HHI: {hhi:.0f}', 
                va='center', fontsize=8, color='#c9d1d9')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_18_competitive_intensity.png')
    plt.show()

