"""
Graph 10: Risk-Return Portfolio
Theme: The Risk
Insight: Top-left quadrant = best (high return, low risk)
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Risk-Return Portfolio graph.
    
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
    
    # Categorize
    def categorize(hs):
        hs = str(hs)
        if hs in ['27', '26']: return 'Fuels & Mining'
        elif hs in ['71', '72', '73', '74', '75', '76', '78', '79', '80', '81', '82', '83']: return 'Metals & Gems'
        elif hs in ['84', '85', '86', '87', '88', '89', '90', '91']: return 'Machinery & Electronics'
        elif hs in ['28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38']: return 'Chemicals & Pharma'
        elif hs in ['50', '51', '52', '53', '54', '55', '56', '57', '58', '59', '60', '61', '62', '63']: return 'Textiles & Apparel'
        elif hs in ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24']: return 'Agriculture & Food'
        else: return 'Others'
    
    df_sig = df[df['2024 - 2025'] >= 500].copy()
    df_sig['Category'] = df_sig['HSCode'].apply(categorize)
    
    cat_colors = {
        'Fuels & Mining': '#f85149',
        'Metals & Gems': '#f0883e',
        'Machinery & Electronics': '#3fb950',
        'Chemicals & Pharma': '#58a6ff',
        'Textiles & Apparel': '#a371f7',
        'Agriculture & Food': '#ff7b72',
        'Others': '#8b949e'
    }
    
    # Create figure
    fig, ax = plt.subplots(figsize=(18, 14))
    
    df_sig['Size'] = np.sqrt(df_sig['2024 - 2025']) * 4
    
    for cat in df_sig['Category'].unique():
        mask = df_sig['Category'] == cat
        ax.scatter(df_sig[mask]['Growth_Volatility'], df_sig[mask]['CAGR_5yr'],
                  s=df_sig[mask]['Size'], c=cat_colors.get(cat, '#8b949e'),
                  alpha=0.7, edgecolors='white', linewidth=1, label=cat)
    
    # Add quadrant lines
    ax.axhline(y=10, color='#3fb950', linestyle='--', alpha=0.5, linewidth=1)
    ax.axvline(x=20, color='#58a6ff', linestyle='--', alpha=0.5, linewidth=1)
    
    # Label key sectors
    for idx, row in df_sig.iterrows():
        if row['CAGR_5yr'] > 15 or row['2024 - 2025'] > 20000:
            ax.annotate(f"HS{row['HSCode']}", (row['Growth_Volatility'], row['CAGR_5yr']),
                       fontsize=8, color='white', xytext=(5, 5), textcoords='offset points')
    
    ax.set_xlabel('Risk (Growth Volatility - Std Dev of YoY Growth)', fontweight='bold', fontsize=12)
    ax.set_ylabel('Return (5-Year CAGR %)', fontweight='bold', fontsize=12)
    ax.set_title('RISK-RETURN PORTFOLIO VIEW\n(Top Left = High return, Low risk | Sweet Spot)', fontsize=14, fontweight='bold', pad=20)
    ax.legend(loc='lower right', facecolor='#161b22', edgecolor='#58a6ff')
    
    # Add quadrant labels
    ax.text(0.15, 0.95, '🏆 LOW RISK\nHIGH RETURN', transform=ax.transAxes, fontsize=10, color='#3fb950', fontweight='bold')
    ax.text(0.85, 0.95, '⚠️ HIGH RISK\nHIGH RETURN', transform=ax.transAxes, fontsize=10, color='#f0883e', fontweight='bold', ha='right')
    ax.text(0.15, 0.05, '🐌 LOW RISK\nLOW RETURN', transform=ax.transAxes, fontsize=10, color='#58a6ff', fontweight='bold')
    ax.text(0.85, 0.05, '🚫 HIGH RISK\nLOW RETURN', transform=ax.transAxes, fontsize=10, color='#f85149', fontweight='bold', ha='right')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_10_risk_return_portfolio.png')
    plt.show()

