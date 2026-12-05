
"""
Live Vehicle Analytics Dashboard
Elansol Technologies - Vision Engineering Assignment
"""

import json
import streamlit as st
import pandas as pd

from src.config import (
    DASHBOARD_TITLE,
    VEHICLE_CLASSES,
    ANALYTICS_FILE
)


def load_analytics():
    """Load vehicle statistics from JSON file."""

    default_data = {
        "total_vehicles": 0,
        "vehicle_counts": {
            vehicle: 0 for vehicle in VEHICLE_CLASSES
        }
    }

    if not ANALYTICS_FILE.exists():
        return default_data

    try:
        with open(ANALYTICS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        counts = data.get("vehicle_counts", {})

        return {
            "total_vehicles": data.get(
                "total_vehicles", 0
            ),
            "vehicle_counts": {
                vehicle: counts.get(vehicle, 0)
                for vehicle in VEHICLE_CLASSES
            }
        }

    except (json.JSONDecodeError, OSError):
        return default_data


@st.fragment(run_every=2)
def live_statistics():
    """Refresh dashboard statistics every two seconds."""

    statistics = load_analytics()
    counts = statistics["vehicle_counts"]

    st.subheader("Live Vehicle Statistics")

    # Total Vehicles
    st.metric(
        label="Total Vehicles Detected",
        value=statistics["total_vehicles"]
    )

    st.divider()

    # Individual Vehicle Counts
    columns = st.columns(4)

    for column, vehicle in zip(columns, VEHICLE_CLASSES):
        with column:
            st.metric(
                label=vehicle,
                value=counts.get(vehicle, 0)
            )

    st.divider()

    # Bar Chart
    st.subheader("Vehicle Count Analytics")

    chart_data = pd.DataFrame({
        "Vehicle Type": list(counts.keys()),
        "Count": list(counts.values())
    })

    st.bar_chart(
        chart_data,
        x="Vehicle Type",
        y="Count"
    )

    # Data Table
    st.subheader("Vehicle Statistics Table")

    st.dataframe(
        chart_data,
        use_container_width=True,
        hide_index=True
    )

    st.caption("Dashboard auto-refreshes every 2 seconds.")


def run_dashboard():
    """Launch vehicle analytics dashboard."""

    st.set_page_config(
        page_title=DASHBOARD_TITLE,
        page_icon="🚗",
        layout="wide"
    )

    st.title("🚘 Vehicle Detection & Analytics")
    st.caption(
        "Elansol Technologies | Vision Engineering"
    )

    st.markdown(
        "Real-Time Vehicle Detection, Tracking and Analytics System"
    )

    live_statistics()


if __name__ == "__main__":
    run_dashboard()
