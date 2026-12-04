
# CV Intern Assignment
## NVIDIA DeepStream Video Analytics

### 1. Project Overview

This project is developed as part of the
Elansol Technologies CV Intern Assignment.

The objective is to understand and develop
a video analytics application using NVIDIA
DeepStream SDK.

### 2. Project Objectives

- Understand video analytics pipelines.
- Learn NVIDIA DeepStream SDK.
- Process video streams.
- Understand AI-based video inference.
- Configure and execute a video pipeline.

### 3. Technologies

- Python 3.11
- NVIDIA DeepStream SDK
- GStreamer
- OpenCV
- Git and GitHub

### 4. Project Structure

```text
CV_Intern_Assignment/
├── config/
├── data/
├── models/
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── main.py
│   ├── pipeline.py
│   └── utils.py
├── tests/
├── notebooks/
├── requirements.txt
├── .gitignore
└── README.md
```

### 5. Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project directory:

```bash
cd CV_Intern_Assignment
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\activate
```

### 6. Dependencies

Install Python dependencies:

```bash
pip install -r requirements.txt
```

NVIDIA DeepStream SDK, GStreamer and
compatible NVIDIA drivers must be configured
separately.

### 7. Execution

Run the application:

```bash
python -m src.main
```

### 8. Pipeline Configuration

Configuration file:

```text
config/deepstream_config.txt
```

Pipeline settings will include:

- Video source
- Stream multiplexer
- Primary inference engine
- Video processing
- Output configuration

### 9. Testing

Unit tests and pipeline validation
will be added during implementation.

### 10. Development Status

- Project structure: Created
- Python environment: Configured
- DeepStream integration: Pending
- Video analytics pipeline: Pending
- Live demonstration: Pending

### 11. Author

Laxman Pawar

B.Tech in Artificial Intelligence
and Data Science
