"""
Graph 1: India Exports Trend (FY20 → FY25)
Theme: The Opportunity
Insight: Market grew $322B → $437B (+36%) in 5 years
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the India Exports Trend graph.
    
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
    
    # Define years
    years = ['2019 - 2020', '2020 - 2021', '2021 - 2022', '2022 - 2023', '2023 - 2024', '2024 - 2025']
    year_labels = ['FY20', 'FY21', 'FY22', 'FY23', 'FY24', 'FY25']
    
    # Calculate yearly totals (in USD Billion)
    yearly_totals = [df[year].sum() / 1000 for year in years]
    
    # Create figure
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Plot line chart
    ax.plot(year_labels, yearly_totals, 'o-', color='#58a6ff', linewidth=3, markersize=12, markerfacecolor='#3fb950', markeredgecolor='white', markeredgewidth=2)
    ax.fill_between(year_labels, yearly_totals, alpha=0.3, color='#58a6ff')
    
    # Add value labels
    for i, (year, value) in enumerate(zip(year_labels, yearly_totals)):
        ax.annotate(f'${value:.0f}B', (year, value), textcoords="offset points", xytext=(0, 15), ha='center', fontsize=12, fontweight='bold', color='#3fb950')
    
    # Calculate growth
    total_growth = yearly_totals[-1] - yearly_totals[0]
    pct_growth = (yearly_totals[-1] / yearly_totals[0] - 1) * 100
    
    # Add growth annotation
    ax.annotate(f'+${total_growth:.0f}B\n(+{pct_growth:.0f}%)', xy=(year_labels[-1], yearly_totals[-1]), xytext=(20, -30), textcoords='offset points', fontsize=14, fontweight='bold', color='#3fb950',
                arrowprops=dict(arrowstyle='->', color='#3fb950', lw=2))
    
    # Labels and title
    ax.set_xlabel('Fiscal Year', fontweight='bold', fontsize=12)
    ax.set_ylabel('Total Exports ($ Billion)', fontweight='bold', fontsize=12)
    ax.set_title('INDIA EXPORTS TREND (FY20 → FY25)\nTotal Market Growth Over 5 Years', fontsize=16, fontweight='bold', pad=20)
    
    # Add COVID marker
    ax.axvline(x=1, color='#f85149', linestyle='--', alpha=0.5, linewidth=2)
    ax.text(1.1, max(yearly_totals) * 0.7, 'COVID\nImpact', fontsize=10, color='#f85149', alpha=0.8)
    
    ax.set_ylim(0, max(yearly_totals) * 1.15)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_01_india_exports_trend.png')
    plt.show()

