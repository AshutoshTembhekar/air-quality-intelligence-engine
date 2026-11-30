# 🌫️ AirPulse — Air Quality Intelligence Engine

**A Multi-Pollutant Environmental Intelligence Platform**

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111+-009688.svg)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35+-FF4B4B.svg)](https://streamlit.io/)
[![CI](https://github.com/AshutoshTembhekar/air-quality-intelligence-engine/actions/workflows/ci.yml/badge.svg)](https://github.com/AshutoshTembhekar/air-quality-intelligence-engine/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

🌐 **[Launch Live Interactive AQI Simulator](https://ashutoshtembhekar.github.io/air-quality-intelligence-engine/)**

[![AirPulse Air Quality Dashboard](dashboard_preview.png)](https://ashutoshtembhekar.github.io/air-quality-intelligence-engine/)
*Click the preview above to test real-time what-if pollutant scenarios in your browser.*

---

## Overview

Air pollution measurements are difficult to interpret without translating individual pollutant concentrations into meaningful indicators of environmental conditions.

**AirPulse** addresses this problem by implementing a pollutant-based AQI calculation engine that converts supported pollutant concentrations into sub-indices, identifies the dominant pollutant, and presents the resulting air quality classification alongside contextual health guidance.

The application combines a **FastAPI REST microservice** with a **Streamlit dashboard**, containerized with Docker and verified by automated `pytest` CI.

---

## Key Features

- **AQI Calculation Engine:** Calculates pollutant sub-indices using piecewise linear interpolation based on CPCB/NAAQS AQI breakpoints.
- **Dominant Pollutant Attribution:** Identifies the pollutant with the highest calculated sub-index.
- **Dynamic Health Advisories:** Maps AQI classifications to contextual health guidance.
- **REST API:** Exposes AQI calculation functionality through a FastAPI endpoint (`POST /api/v1/aqi/calculate`).
- **Interactive Dashboard & Live Simulator:** Visualizes AQI classifications, pollutant sub-indices, and what-if scenarios via Streamlit and GitHub Pages.
- **Schema Validation & Testing:** Enforces Pydantic request validation with automated `pytest` + `TestClient` CI checks.
- **API Documentation:** Provides interactive API documentation through Swagger UI.

---

## Platform Architecture

AirPulse follows a client-server architecture in which the Streamlit interface communicates with a FastAPI backend responsible for validation, AQI computation, and response generation.

```mermaid
flowchart LR
    A[User / Dashboard Input] --> B[Streamlit Interface]
    B -->|HTTP POST JSON| C[FastAPI REST API]
    C --> D[Pydantic Validation]
    D --> E[AQI Calculation Engine]
    E --> F[Pollutant Sub-Indices]
    F --> G[Dominant Pollutant]
    G --> H[AQI Classification & Advisory]
    H -->|Validated JSON Response| B
    B --> I[Interactive Visualizations]
```

### Application Components

| Component | Responsibility |
| :--- | :--- |
| **Streamlit UI** | User inputs, AQI visualization, and interactive pollutant analysis |
| **FastAPI** | API routing and service layer |
| **Pydantic** | Request data validation and structured schemas |
| **AQI Engine** | Pollutant sub-index calculation |
| **Dominant Pollutant Logic** | Identifies the maximum pollutant sub-index |
| **Advisory Logic** | Generates classification-based health guidance |
| **Plotly** | Interactive visual components |

---

## AQI Calculation Methodology

### 1. Pollutant Sub-Index Calculation
AirPulse calculates pollutant-specific sub-indices using piecewise linear interpolation between concentration breakpoints and their corresponding AQI values.

For a pollutant concentration $C_p$ falling within a defined breakpoint interval, its sub-index $I_p$ is calculated as:

$$I_p = \frac{I_{hi} - I_{lo}}{B_{hi} - B_{lo}} (C_p - B_{lo}) + I_{lo}$$

Where:

| Variable | Description |
| :--- | :--- |
| $C_p$ | Observed concentration of pollutant $p$ |
| $B_{lo}$ | Lower concentration breakpoint |
| $B_{hi}$ | Upper concentration breakpoint |
| $I_{lo}$ | AQI value associated with the lower breakpoint |
| $I_{hi}$ | AQI value associated with the upper breakpoint |

### 2. Overall AQI Calculation
The overall AQI is determined by the highest calculated pollutant sub-index among the supported pollutants:

$$\text{AQI} = \max\left(I_{\text{PM2.5}},\; I_{\text{PM10}},\; I_{\text{NO2}},\; I_{\text{SO2}},\; I_{\text{CO}}\right)$$

The pollutant associated with the highest sub-index is identified as the dominant pollutant:

$$p_{\text{dominant}} = \arg\max_p (I_p)$$

### 3. AQI Classification

| AQI Range | Classification |
| :--- | :--- |
| 0–50 | Good |
| 51–100 | Satisfactory |
| 101–200 | Moderate |
| 201–300 | Poor |
| 301–400 | Very Poor |
| 401–500 | Severe |

---

## API Specification

### Endpoint
`POST /api/v1/aqi/calculate`

### Example Request
```json
{
  "pm25": 54.7,
  "pm10": 84.7,
  "no2": 42.4,
  "so2": 11.5,
  "co": 2.18,
  "nox": 91.8,
  "vocs": 112.2,
  "co2": 439.3,
  "temperature": 30.5
}
```

### Example Response
```json
{
  "overall_aqi": 103.1,
  "category": "Moderate",
  "dominant_pollutant": "CO",
  "sub_indices": {
    "PM2.5": 91.2,
    "PM10": 84.7,
    "NO2": 53.0,
    "SO2": 14.4,
    "CO": 103.1
  },
  "color_hex": "#e67e22",
  "health_advisory": "Breathing discomfort to people with lung, asthma, and heart diseases.",
  "actionable_guidance": "Consider reducing prolonged outdoor exertion."
}
```

### Interactive API Documentation
[![AirPulse Swagger API Documentation](swagger_docs_preview.png)](swagger_docs_preview.png)

- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **OpenAPI Schema:** `http://127.0.0.1:8000/openapi.json`

---

## Repository Structure

```mermaid
flowchart TD
    A["air-quality-intelligence-engine/"]
    A --> B[".github/workflows/ci.yml"]
    A --> C["docs/index.html (Live AQI Simulator)"]
    A --> D["tests/test_api.py"]
    A --> E["api.py (FastAPI backend & AQI engine)"]
    A --> F["app.py (Streamlit dashboard)"]
    A --> G["air_quality_dataset.csv"]
    A --> H["Dockerfile & docker-compose.yml"]
    A --> I["requirements.txt"]
    A --> J["LICENSE & README.md"]
```

---

## Getting Started

### Option A — One-Command Docker Compose (Recommended)
Run both the FastAPI backend (`:8000`) and Streamlit dashboard (`:8501`) together:
```bash
git clone [https://github.com/AshutoshTembhekar/air-quality-intelligence-engine.git](https://github.com/AshutoshTembhekar/air-quality-intelligence-engine.git)
cd air-quality-intelligence-engine
docker compose up --build
```

### Option B — Local Python Setup
```bash
git clone [https://github.com/AshutoshTembhekar/air-quality-intelligence-engine.git](https://github.com/AshutoshTembhekar/air-quality-intelligence-engine.git)
cd air-quality-intelligence-engine
pip install -r requirements.txt
```

**Launch FastAPI Backend (Terminal 1):**
```bash
uvicorn api:app --reload --port 8000
```

**Launch Streamlit Dashboard (Terminal 2):**
```bash
streamlit run app.py
```

**Run Automated Tests:**
```bash
pytest -v
```

---

## Limitations
- AQI results depend on the pollutant measurements and inputs provided to the calculation engine.
- The AQI calculation is limited to the pollutant parameters and breakpoint logic implemented in the application.
- Health advisories are generalized contextual guidance and are not personalized medical recommendations.
- The application is an analytical and educational tool, not a replacement for official air quality monitoring systems.

## Future Scope
- Integrate live air quality data sources (e.g., OpenAQ / CPCB live feeds).
- Add historical AQI trend analysis and forecasting.
- Introduce geospatial air quality visualization.
- Expand pollutant coverage (O₃, NH₃, Pb) and anomaly alerting.

---

## License
Released under the [MIT License](LICENSE).

## Author
**Ashutosh Tembhekar**  
Data Analytics | Python | SQL | Statistical Analysis  
[GitHub](https://github.com/AshutoshTembhekar) | [LinkedIn](https://www.linkedin.com/in/ashutoshtembhekar/)