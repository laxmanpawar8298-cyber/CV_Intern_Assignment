"""
Vehicle Analytics Dashboard.
Displays live vehicle statistics from the pipeline JSON file.
"""

import json
import streamlit as st

from src.config import (
    DASHBOARD_TITLE,
    VEHICLE_CLASSES,
    ANALYTICS_FILE
)


def load_analytics():
    """Load analytics data from JSON file."""

    if not ANALYTICS_FILE.exists():
        return {
            "total_vehicles": 0,
            "vehicle_counts": {
                vehicle: 0 for vehicle in VEHICLE_CLASSES
            }
        }

    try:
        with open(ANALYTICS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data

    except (json.JSONDecodeError, OSError):
        return {
            "total_vehicles": 0,
            "vehicle_counts": {
                vehicle: 0 for vehicle in VEHICLE_CLASSES
            }
        }


@st.fragment(run_every="2s")
def display_live_statistics():
    """Refresh only the live statistics section every two seconds."""

    statistics = load_analytics()
    counts = statistics["vehicle_counts"]

    st.subheader("Live Vehicle Statistics")

    st.metric(
        "Total Vehicles Detected",
        statistics["total_vehicles"]
    )

    columns = st.columns(len(VEHICLE_CLASSES))

    for column, vehicle in zip(columns, VEHICLE_CLASSES):
        with column:
            st.metric(vehicle, counts.get(vehicle, 0))

    st.divider()

    st.subheader("Vehicle Count Analytics")
    st.bar_chart(counts)

    st.caption("Dashboard data updates every 2 seconds")


def run_dashboard():
    """Launch the vehicle analytics dashboard."""

    st.set_page_config(
        page_title=DASHBOARD_TITLE,
        page_icon="🚗",
        layout="wide"
    )

    st.title("Vehicle Detection & Analytics")
    st.caption("Elansol Technologies | Vision Engineering")

    # Update only the dashboard metrics and chart, not the full page.
    display_live_statistics()


if __name__ == "__main__":
    run_dashboard()
