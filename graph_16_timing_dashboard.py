"""
Graph 16: Timing Dashboard
Theme: The Timing
Insight: 12 say "ENTER NOW", 15 say "WAIT"—clear signals
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_graph(data_path='/tmp/india_exports_analysis.csv', output_path=None):
    """
    Creates the Timing Dashboard graph.
    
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
    
    # Calculate momentum
    df_sig['Recent_Growth'] = ((df_sig['2024 - 2025'] / df_sig['2022 - 2023'].replace(0, np.nan)) ** 0.5 - 1) * 100
    df_sig['Recent_Growth'] = df_sig['Recent_Growth'].fillna(0)
    df_sig['Momentum_Delta'] = df_sig['Recent_Growth'] - df_sig['CAGR_5yr']
    
    # Create timing signal
    df_sig['Timing_Signal'] = df_sig.apply(lambda row: 
        '🟢 ENTER NOW' if row['Momentum_Delta'] > 5 and row['Recent_Growth'] > 10 else
        '🟡 WATCH' if row['CAGR_5yr'] > 5 and abs(row['Momentum_Delta']) < 5 else
        '🔴 WAIT' if row['Momentum_Delta'] < -5 else
        '⚪ NEUTRAL', axis=1)
    
    # Count by signal
    signal_counts = df_sig['Timing_Signal'].value_counts()
    signal_colors = {'🟢 ENTER NOW': '#3fb950', '🟡 WATCH': '#f0883e', '🔴 WAIT': '#f85149', '⚪ NEUTRAL': '#8b949e'}
    
    # Create figure
    fig, ax = plt.subplots(figsize=(18, 12))
    
    x = np.arange(len(signal_counts))
    colors = [signal_colors.get(s, '#8b949e') for s in signal_counts.index]
    bars = ax.bar(x, signal_counts.values, color=colors, edgecolor='white', width=0.6)
    
    ax.set_xticks(x)
    ax.set_xticklabels(signal_counts.index, fontsize=12)
    ax.set_ylabel('Number of Sectors', fontweight='bold', fontsize=12)
    ax.set_title('TIMING SIGNAL DASHBOARD\n(When should a new exporter enter each sector?)', fontsize=16, fontweight='bold', pad=20)
    
    # Add value labels
    for bar, count in zip(bars, signal_counts.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, str(count),
                ha='center', fontsize=14, fontweight='bold', color='#c9d1d9')
    
    # Add explanation box
    explanation = """
🟢 ENTER NOW: Accelerating growth + Strong recent performance
🟡 WATCH: Stable growth, monitor for opportunity
🔴 WAIT: Decelerating - may be too late or wrong time
⚪ NEUTRAL: No strong signal either way
"""
    ax.text(0.98, 0.98, explanation, transform=ax.transAxes, fontsize=10, 
            verticalalignment='top', horizontalalignment='right',
            bbox=dict(boxstyle='round', facecolor='#21262d', edgecolor='#58a6ff'))
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, facecolor='#0d1117', bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    fig = create_graph(output_path='graph_16_timing_dashboard.png')
    plt.show()

