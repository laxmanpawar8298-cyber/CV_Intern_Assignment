
"""
Professional Vehicle Detection & Analytics Dashboard
Elansol Technologies | Vision Engineering
"""

import cv2
import streamlit as st
import pandas as pd
from ultralytics import YOLO

from src.config import DASHBOARD_TITLE, VEHICLE_CLASSES, CONFIDENCE_THRESHOLD
from src.tracker import VehicleTracker
from src.analytics import VehicleAnalytics


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title=DASHBOARD_TITLE,
    page_icon="🚘",
    layout="wide"
)


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #07111f, #101d32);
    color: white;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    background: linear-gradient(120deg, #142b48, #173e60);
    padding: 28px;
    border-radius: 18px;
    border: 1px solid #285174;
    margin-bottom: 24px;
}

.hero h1 {
    color: white;
    font-size: 32px;
}

.hero p {
    color: #a9c4df;
}

.section-title {
    color: #d9eaff;
    font-size: 21px;
    font-weight: 700;
    margin: 12px 0;
}

.metric-card {
    background: linear-gradient(145deg, #142a43, #1b3553);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #294b6c;
    min-height: 110px;
}

.metric-label {
    color: #a8c4df;
    font-size: 14px;
}

.metric-value {
    color: white;
    font-size: 30px;
    font-weight: 750;
    margin-top: 7px;
}

/* START BUTTON - GREEN */

div[data-testid="stButton"] button[kind="primary"] {
    background: linear-gradient(135deg, #16a34a, #15803d);
    color: white;
    border: 1px solid #22c55e;
    border-radius: 12px;
    min-height: 48px;
    font-weight: 700;
}

div[data-testid="stButton"] button[kind="primary"]:hover {
    background: #166534;
    color: white;
}

/* STOP BUTTON - RED */

div[data-testid="stButton"] button[kind="secondary"] {
    background: linear-gradient(135deg, #dc2626, #991b1b);
    color: white;
    border: 1px solid #ef4444;
    border-radius: 12px;
    min-height: 48px;
    font-weight: 700;
}

div[data-testid="stButton"] button[kind="secondary"]:hover {
    background: #7f1d1d;
    color: white;
}

/* RESET BUTTON - ORANGE */

div[data-testid="stButton"] button[kind="tertiary"] {
    background: linear-gradient(135deg, #ea580c, #c2410c);
    color: white;
    border: 1px solid #fb923c;
    border-radius: 12px;
    min-height: 48px;
    font-weight: 700;
}

div[data-testid="stButton"] button[kind="tertiary"]:hover {
    background: #9a3412;
    color: white;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# YOLO MODEL
# ==================================================

@st.cache_resource
def load_model():
    return YOLO("yolov8n.pt")


# ==================================================
# SESSION STATE
# ==================================================

if "camera_running" not in st.session_state:
    st.session_state.camera_running = False

if "camera" not in st.session_state:
    st.session_state.camera = None

if "tracker" not in st.session_state:
    st.session_state.tracker = VehicleTracker()

if "analytics" not in st.session_state:
    st.session_state.analytics = VehicleAnalytics()

if "model" not in st.session_state:
    st.session_state.model = None


# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="hero">
    <h1>🚘 Vehicle Intelligence Dashboard</h1>
    <p>AI-Powered Vehicle Detection, Tracking & Real-Time Analytics</p>
    <p>Elansol Technologies | Vision Engineering Internship</p>
</div>
""", unsafe_allow_html=True)


# ==================================================
# CAMERA CONTROL BUTTONS
# ==================================================

button1, button2, button3, status_col = st.columns([1, 1, 1, 2])


# START CAMERA

with button1:

    if st.button(
        "▶ Start Camera",
        type="primary",
        use_container_width=True,
        key="start_camera_final"
    ):

        if not st.session_state.camera_running:

            camera = cv2.VideoCapture(0)

            if camera.isOpened():

                st.session_state.camera = camera
                st.session_state.model = load_model()
                st.session_state.camera_running = True

                st.rerun()

            else:
                camera.release()
                st.error("Unable to open camera.")


# STOP CAMERA

with button2:

    if st.button(
        "⏹ Stop Camera",
        type="secondary",
        use_container_width=True,
        key="stop_camera_final"
    ):

        if st.session_state.camera is not None:
            st.session_state.camera.release()

        st.session_state.camera = None
        st.session_state.camera_running = False

        st.rerun()


# RESET COUNTS

with button3:

    if st.button(
        "🔄 Reset Counts",
        type="tertiary",
        use_container_width=True,
        key="reset_counts_final"
    ):

        st.session_state.analytics.reset_counts()
        st.session_state.tracker = VehicleTracker()

        st.session_state.analytics.save_statistics()

        st.rerun()


# CAMERA STATUS

with status_col:

    if st.session_state.camera_running:
        st.success("🟢 CAMERA LIVE")
    else:
        st.info("⚪ CAMERA STOPPED")


st.divider()


# ==================================================
# METRIC CARD
# ==================================================

def metric_card(label, value):

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# LIVE DASHBOARD
# ==================================================

@st.fragment(run_every="200ms")
def display_live_dashboard():

    # PROCESS CAMERA FRAME

    if st.session_state.camera_running:

        camera = st.session_state.camera

        if camera is not None:

            ret, frame = camera.read()

            if ret:

                results = st.session_state.model.predict(
                    source=frame,
                    classes=[2, 3, 5, 7],
                    conf=0.25,
                    device="cpu",
                    verbose=False
                )

                class_mapping = {
                    2: "Car",
                    3: "Motorcycle",
                    5: "Bus",
                    7: "Truck"
                }

                detections = []

                for box in results[0].boxes:

                    x1, y1, x2, y2 = box.xyxy[0].tolist()
                    class_id = int(box.cls[0])
                    confidence = float(box.conf[0])

                    vehicle_name = class_mapping.get(class_id)

                    if vehicle_name:

                        detections.append({
                            "class_name": vehicle_name,
                            "confidence": confidence,
                            "bbox": [x1, y1, x2, y2]
                        })

                tracks = st.session_state.tracker.update_tracks(
                    detections
                )

                analytics = st.session_state.analytics

                analytics.update_counts(tracks)
                analytics.save_statistics()

                stats = analytics.get_statistics()

                for track in tracks:

                    x1, y1, x2, y2 = map(
                        int, track["bbox"]
                    )

                    label = (
                        f"{track['class_name']} "
                        f"ID:{track['track_id']} "
                        f"{track['confidence']:.2f}"
                    )

                    cv2.rectangle(
                        frame,
                        (x1, y1),
                        (x2, y2),
                        (0, 255, 0),
                        2
                    )

                    cv2.putText(
                        frame,
                        label,
                        (x1, max(y1 - 10, 20)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (0, 255, 0),
                        2
                    )

                cv2.putText(
                    frame,
                    f"TOTAL VEHICLES: {stats['total_vehicles']}",
                    (20, 35),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2
                )

                frame_rgb = cv2.cvtColor(
                    frame,
                    cv2.COLOR_BGR2RGB
                )

                # Display video later in camera section
                camera_frame = frame_rgb

            else:
                camera_frame = None

        else:
            camera_frame = None

    else:
        camera_frame = None


    # CURRENT STATISTICS

    stats = st.session_state.analytics.get_statistics()
    counts = stats["vehicle_counts"]


    # VEHICLE OVERVIEW

    st.markdown(
        '<div class="section-title">📊 Vehicle Overview</div>',
        unsafe_allow_html=True
    )

    metric_columns = st.columns(5)

    with metric_columns[0]:
        metric_card("TOTAL VEHICLES", stats["total_vehicles"])

    for index, vehicle in enumerate(VEHICLE_CLASSES, start=1):

        with metric_columns[index]:

            metric_card(
                vehicle.upper(),
                counts.get(vehicle, 0)
            )


    st.write("")


    # CAMERA AND ANALYTICS

    camera_col, analytics_col = st.columns([1.5, 1])


    # CAMERA SECTION

    with camera_col:

        st.markdown(
            '<div class="section-title">📹 Live Camera Feed</div>',
            unsafe_allow_html=True
        )

        if st.session_state.camera_running:

            if camera_frame is not None:

                st.image(
                    camera_frame,
                    channels="RGB",
                    use_container_width=True
                )

            else:
                st.warning("Unable to read camera frame.")

        else:

            st.info(
                "Camera is stopped. Click Start Camera to begin detection."
            )


    # ANALYTICS SECTION

    with analytics_col:

        st.markdown(
            '<div class="section-title">📈 Vehicle Analytics</div>',
            unsafe_allow_html=True
        )

        chart_data = pd.DataFrame({
            "Vehicle": list(counts.keys()),
            "Count": list(counts.values())
        })

        st.bar_chart(
            chart_data,
            x="Vehicle",
            y="Count",
            color="#38bdf8"
        )

        st.markdown(
            '<div class="section-title">📋 Detection Summary</div>',
            unsafe_allow_html=True
        )

        for vehicle in VEHICLE_CLASSES:

            count = counts.get(vehicle, 0)

            st.write(f"🚗 **{vehicle}:** {count}")

        st.caption("Statistics refresh automatically.")


# DISPLAY DASHBOARD

display_live_dashboard()


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "Elansol Technologies | Vehicle Detection & Analytics | "
    "YOLOv8 + OpenCV + Streamlit"
)
