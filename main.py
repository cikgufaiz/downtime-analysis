import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

def init_ui():
    """Initialize the Streamlit UI configuration."""
    st.set_page_config(page_title="Downtime Analysis", layout="wide")
    st.title("⏱️ Downtime Analysis Report")

@st.cache_data
def load_downtime_data():
    """Generate or load downtime data."""
    machines = ['cnc1', 'cnc2', 'lathe', 'press', 'drill', 'weld']
    weeks = ['week 1', 'week 2', 'week 3', 'week 4']
    np.random.seed(42)
    data = {m: [np.random.randint(10, 120) for _ in weeks] for m in machines}
    return pd.DataFrame(data, index=weeks)

def main():
    init_ui()
    
    # Load data
    df = load_downtime_data()
    machines = df.columns.tolist()
    
    # Calculate metrics
    total_downtime = df.sum()
    avg_downtime = df.mean()
    worst_machine = total_downtime.idxmax()

    # Display metrics
    st.subheader("📊 Machine Downtime Summary")
    cols = st.columns(len(machines))
    for i, m in enumerate(machines):
        with cols[i]:
            st.metric(
                label=m.upper(),
                value=f"{total_downtime[m]} min",
                delta=f"Avg: {avg_downtime[m]:.0f} min/week",
                delta_color="inverse" # High downtime is usually bad
            )

    # Display worst machine alert
    st.error(f"🚨 **Highest Downtime Alert:** Machine **{worst_machine.upper()}** has the highest total downtime at **{total_downtime[worst_machine]}** minutes.")

    # Create visualizations
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    # Left: Stacked by week
    df.plot(kind='bar', stacked=True, ax=ax1, colormap='viridis')
    ax1.set_title('Weekly Downtime Distribution', fontweight='bold')
    ax1.set_ylabel('Downtime (Minutes)')
    ax1.set_xlabel('Week')
    ax1.legend(title="Machines", bbox_to_anchor=(1.05, 1), loc='upper left')
    ax1.grid(axis='y', alpha=0.3)

    # Right: Total downtime horizontal bar
    colors = ['#e74c3c' if m == worst_machine else '#3498db' for m in machines]
    ax2.barh(machines, total_downtime, color=colors)
    ax2.set_title('Cumulative Downtime by Machine', fontweight='bold')
    ax2.set_xlabel('Total Minutes')
    for i, v in enumerate(total_downtime):
        ax2.text(v + 3, i, f'{v} min', va='center', fontweight='bold')
    ax2.grid(axis='x', alpha=0.3)

    plt.tight_layout()
    st.pyplot(fig)

if __name__ == "__main__":
    main()