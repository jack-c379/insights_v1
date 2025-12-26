"""
Graph 20: Quick Reference Card
Theme: The Decision
Insight: Decision card: START NOW / PLAN / MONITOR
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Quick Reference Card graph.
    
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
    
    # Calculate scores
    df_sig['Recent_Growth'] = ((df_sig['2024 - 2025'] / df_sig['2022 - 2023'].replace(0, np.nan)) ** 0.5 - 1) * 100
    df_sig['Recent_Growth'] = df_sig['Recent_Growth'].fillna(0)
    df_sig['Momentum_Delta'] = df_sig['Recent_Growth'] - df_sig['CAGR_5yr']
    
    df_sig['Growth_Score'] = df_sig['CAGR_5yr'].clip(-10, 30).apply(lambda x: (x + 10) / 40 * 25)
    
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
    df_sig['Stability_Score'] = df_sig['Growth_Volatility'].fillna(20).apply(lambda x: max(0, 25 - x))
    df_sig['Timing_Score'] = df_sig['Momentum_Delta'].clip(-15, 15).apply(lambda x: (x + 15) / 30 * 25)
    df_sig['Entrepreneur_Score'] = (df_sig['Growth_Score'] + df_sig['Accessibility_Score'] + 
                                     df_sig['Stability_Score'] + df_sig['Timing_Score'])
    
    # Top 10
    top10 = df_sig.nlargest(10, 'Entrepreneur_Score')
    
    # Create figure
    fig, ax = plt.subplots(figsize=(18, 14))
    ax.axis('off')
    
    # Create table data
    table_data = []
    for i, (_, row) in enumerate(top10.iterrows()):
        action = "🚀 START NOW" if row['Timing_Score'] > 15 else "📋 PLAN ENTRY" if row['Timing_Score'] > 10 else "👀 MONITOR"
        risk = "LOW" if row['Stability_Score'] > 18 else "MEDIUM" if row['Stability_Score'] > 12 else "HIGH"
        risk_color = "🟢" if risk == "LOW" else "🟡" if risk == "MEDIUM" else "🔴"
        
        table_data.append([
            f"#{i+1}",
            f"HS {row['HSCode']}",
            row['Commodity'][:30],
            f"{row['Entrepreneur_Score']:.0f}/100",
            f"{row['CAGR_5yr']:.0f}%",
            f"${row['2024 - 2025']/1000:.1f}B",
            f"{risk_color} {risk}",
            action
        ])
    
    columns = ['Rank', 'HS Code', 'Sector', 'Score', 'CAGR', 'Value', 'Risk', 'Action']
    
    table = ax.table(cellText=table_data, colLabels=columns, loc='center', cellLoc='center',
                     colColours=['#58a6ff']*8, cellColours=[['#21262d']*8]*10)
    
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 2)
    
    # Style header
    for i in range(len(columns)):
        table[(0, i)].set_text_props(fontweight='bold', color='white')
        table[(0, i)].set_facecolor('#58a6ff')
    
    # Color rows by rank
    for i in range(1, 11):
        for j in range(len(columns)):
            if i <= 3:
                table[(i, j)].set_facecolor('#1f3d1f')  # Green tint for top 3
            elif i <= 6:
                table[(i, j)].set_facecolor('#1f2d3d')  # Blue tint for 4-6
            else:
                table[(i, j)].set_facecolor('#21262d')
    
    ax.set_title('🎯 TOP 10 ENTREPRENEUR RECOMMENDATIONS\n(Quick Reference Card)', fontsize=16, fontweight='bold', pad=20, color='#c9d1d9')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_20_quick_reference.png')
    plt.show()

