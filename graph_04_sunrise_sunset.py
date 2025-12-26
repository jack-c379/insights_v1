"""
Graph 4: Sunrise vs Sunset Sectors
Theme: The Opportunity
Insight: Electronics/Food rising; Gems/Apparel setting—ride the sunrise
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Sunrise vs Sunset Sectors graph.
    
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
    
    # Calculate share change
    total_fy20 = df['2019 - 2020'].sum()
    total_fy25 = df['2024 - 2025'].sum()
    df['Share_FY20'] = (df['2019 - 2020'] / total_fy20) * 100
    df['Share_FY25'] = (df['2024 - 2025'] / total_fy25) * 100
    df['Share_Change'] = df['Share_FY25'] - df['Share_FY20']
    
    # Filter significant sectors
    df_sig = df[df['2024 - 2025'] >= 500].copy()
    
    # Get sunrise (gaining share + growing) and sunset (losing share + declining/slow)
    sunrise = df_sig[(df_sig['Share_Change'] > 0.3) & (df_sig['CAGR_5yr'] > 8)].nlargest(8, 'Share_Change')
    sunset = df_sig[(df_sig['Share_Change'] < -0.3) | (df_sig['CAGR_5yr'] < 3)].nsmallest(8, 'Share_Change')
    
    # Create figure
    fig, axes = plt.subplots(1, 2, figsize=(18, 10))
    
    # Sunrise sectors
    sunrise['Label'] = 'HS ' + sunrise['HSCode'] + ': ' + sunrise['Commodity'].str[:25]
    colors_sunrise = plt.cm.Greens(np.linspace(0.4, 0.9, len(sunrise)))[::-1]
    
    bars1 = axes[0].barh(range(len(sunrise)), sunrise['Share_Change'], color=colors_sunrise, edgecolor='white')
    axes[0].set_yticks(range(len(sunrise)))
    axes[0].set_yticklabels(sunrise['Label'], fontsize=10)
    axes[0].invert_yaxis()
    axes[0].set_xlabel('Market Share Change (pp)', fontweight='bold')
    axes[0].set_title('🌅 SUNRISE SECTORS\n(Gaining Share + High Growth)', fontsize=14, fontweight='bold', color='#3fb950')
    
    for i, (change, cagr) in enumerate(zip(sunrise['Share_Change'], sunrise['CAGR_5yr'])):
        axes[0].text(change + 0.1, i, f'+{change:.2f}pp | CAGR: {cagr:.0f}%', va='center', fontsize=9, color='#3fb950')
    
    # Sunset sectors
    sunset['Label'] = 'HS ' + sunset['HSCode'] + ': ' + sunset['Commodity'].str[:25]
    colors_sunset = plt.cm.Reds(np.linspace(0.4, 0.8, len(sunset)))
    
    bars2 = axes[1].barh(range(len(sunset)), sunset['Share_Change'].abs(), color=colors_sunset, edgecolor='white')
    axes[1].set_yticks(range(len(sunset)))
    axes[1].set_yticklabels(sunset['Label'], fontsize=10)
    axes[1].invert_yaxis()
    axes[1].set_xlabel('Market Share Loss (pp)', fontweight='bold')
    axes[1].set_title('🌇 SUNSET SECTORS\n(Losing Share or Slow Growth)', fontsize=14, fontweight='bold', color='#f85149')
    
    for i, (change, cagr) in enumerate(zip(sunset['Share_Change'], sunset['CAGR_5yr'])):
        axes[1].text(abs(change) + 0.1, i, f'{change:.2f}pp | CAGR: {cagr:.0f}%', va='center', fontsize=9, color='#f85149')
    
    plt.suptitle('SUNRISE vs SUNSET: WHERE IS INDIA\'S EXPORT FUTURE?', fontsize=16, fontweight='bold', y=1.02)
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_04_sunrise_sunset.png')
    plt.show()

