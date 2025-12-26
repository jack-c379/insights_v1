"""
Graph 17: Blue Ocean Strategy
Theme: Competition
Insight: Blue Ocean = room for new players; Red Ocean = avoid
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', data_path_4digit='/tmp/india_exports_4digit.csv', output_path=None):
    """
    Creates the Blue Ocean Strategy graph.
    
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
        # Fallback: use Growth_Volatility as proxy for competition
        hhi_df = df[df['2024 - 2025'] >= 500].copy()
        hhi_df['HHI'] = hhi_df['Growth_Volatility'].fillna(20) * 100  # Proxy
        hhi_df['Total_Value'] = hhi_df['2024 - 2025']
    
    # Classify oceans
    hhi_df['Ocean'] = hhi_df.apply(lambda row:
        '🔵 BLUE OCEAN\n(Growing + Fragmented)' if row['CAGR_5yr'] > 8 and row['HHI'] < 2500 else
        '🟣 PURPLE OCEAN\n(Growing + Competitive)' if row['CAGR_5yr'] > 8 and row['HHI'] >= 2500 else
        '🔴 RED OCEAN\n(Slow + Competitive)' if row['CAGR_5yr'] <= 5 and row['HHI'] >= 2500 else
        '🟡 NICHE\n(Slow + Fragmented)', axis=1)
    
    ocean_colors = {
        '🔵 BLUE OCEAN\n(Growing + Fragmented)': '#58a6ff',
        '🟣 PURPLE OCEAN\n(Growing + Competitive)': '#a371f7',
        '🔴 RED OCEAN\n(Slow + Competitive)': '#f85149',
        '🟡 NICHE\n(Slow + Fragmented)': '#f0883e'
    }
    
    # Create figure
    fig, ax = plt.subplots(figsize=(16, 12))
    
    for ocean in hhi_df['Ocean'].unique():
        mask = hhi_df['Ocean'] == ocean
        ax.scatter(hhi_df[mask]['HHI'], hhi_df[mask]['CAGR_5yr'],
                  s=hhi_df[mask]['Total_Value']/10 + 100,
                  c=ocean_colors.get(ocean, '#8b949e'),
                  alpha=0.7, edgecolors='white', linewidth=1, label=ocean)
    
    # Quadrant lines
    ax.axhline(y=8, color='white', linestyle='--', alpha=0.5)
    ax.axvline(x=2500, color='white', linestyle='--', alpha=0.5)
    
    # Label key sectors
    for idx, row in hhi_df[hhi_df['Ocean'].str.contains('BLUE')].head(5).iterrows():
        ax.annotate(f"HS{row['HSCode']}", (row['HHI'], row['CAGR_5yr']),
                   fontsize=9, color='#58a6ff', fontweight='bold', xytext=(5, 5), textcoords='offset points')
    
    ax.set_xlabel('Competition Level (HHI - Higher = More Concentrated)', fontweight='bold', fontsize=12)
    ax.set_ylabel('Growth Rate (5-Year CAGR %)', fontweight='bold', fontsize=12)
    ax.set_title('BLUE OCEAN vs RED OCEAN MAPPING\n(Blue Ocean = Growing markets with room for new players)', fontsize=14, fontweight='bold', pad=20)
    ax.legend(loc='upper right', facecolor='#161b22', edgecolor='#58a6ff')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_17_blue_ocean_strategy.png')
    plt.show()

