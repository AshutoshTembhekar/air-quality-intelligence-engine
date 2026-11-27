
# 🌫️ AirPulse — Air Quality Intelligence Engine

### A Multi-Pollutant Environmental Intelligence Platform

A Python-based environmental intelligence platform combining a FastAPI REST microservice and Streamlit dashboard to calculate air quality indices using CPCB/NAAQS-based pollutant breakpoints, identify dominant pollutants, and generate dynamic health advisories.

<p align="center">
  <img src="dashboard_preview.png" alt="AirPulse Air Quality Dashboard" width="800"/>
</p>

---

## Overview

Air pollution measurements are difficult to interpret without translating individual pollutant concentrations into meaningful indicators of environmental conditions.

**AirPulse** addresses this problem by implementing a pollutant-based AQI calculation engine that converts supported pollutant concentrations into sub-indices, identifies the dominant pollutant and presents the resulting air quality classification alongside contextual health guidance.

The application combines a FastAPI backend with a Streamlit interface, enabling users to interact with the AQI calculation engine through a REST endpoint and a visual dashboard.

The platform is designed as an interactive analytical tool for exploring multi-pollutant air quality scenarios.

---

## Key Features

- **AQI Calculation Engine:** Calculates pollutant sub-indices using piecewise linear interpolation based on CPCB/NAAQS AQI breakpoints implemented in the project.
- **Dominant Pollutant Attribution:** Identifies the pollutant with the highest calculated sub-index.
- **Dynamic Health Advisories:** Maps AQI classifications to contextual health guidance.
- **REST API:** Exposes AQI calculation functionality through a FastAPI endpoint.
- **Interactive Dashboard:** Visualizes AQI classifications, pollutant sub-indices and air quality scenarios through Streamlit.
- **What-If Simulation:** Allows users to modify pollutant inputs and observe changes in calculated AQI outputs.
- **Schema Validation:** Uses Pydantic-based request validation to structure and validate incoming API payloads.
- **API Documentation:** Provides interactive API documentation through Swagger UI.

---

## Platform Architecture

AirPulse follows a client-server architecture in which the Streamlit interface communicates with a FastAPI backend responsible for validation, AQI computation and response generation.

```mermaid
flowchart TD
    A[User / Dashboard Input] --> B[Streamlit Interface]

    B -->|HTTP POST JSON| C[FastAPI REST API]

    C --> D[Pydantic Validation]

    D --> E[AQI Calculation Engine]

    E --> F[Pollutant Sub-Indices]

    F --> G[Dominant Pollutant]

    G --> H[AQI Classification and Advisory]

    H --> I[Validated JSON Response]

    I --> B

    B --> J[Interactive Visualizations]
```

### Application Components

| Component | Responsibility |
|---|---|
| Streamlit UI | User inputs, AQI visualization and interactive pollutant analysis |
| FastAPI | API routing and service layer |
| Pydantic | Request data validation and structured schemas |
| AQI Engine | Pollutant sub-index calculation |
| Dominant Pollutant Logic | Identifies the maximum pollutant sub-index |
| Advisory Logic | Generates classification-based health guidance |
| Plotly | Interactive visual components |

---

## AQI Calculation Methodology

### 1. Pollutant Sub-Index Calculation

AirPulse calculates pollutant-specific sub-indices using piecewise linear interpolation between concentration breakpoints and their corresponding AQI values.

For a pollutant concentration \(C_p\) falling within a defined breakpoint interval, its sub-index \(I_p\) is calculated as:

\[
I_p =
\frac{I_{hi}-I_{lo}}{B_{hi}-B_{lo}}
(C_p-B_{lo})+I_{lo}
\]

Where:

| Variable | Description |
|---|---|
| \(C_p\) | Observed concentration of pollutant \(p\) |
| \(B_{lo}\) | Lower concentration breakpoint |
| \(B_{hi}\) | Upper concentration breakpoint |
| \(I_{lo}\) | AQI value associated with the lower breakpoint |
| \(I_{hi}\) | AQI value associated with the upper breakpoint |

This interpolation approach estimates the AQI sub-index for a pollutant concentration within the applicable breakpoint interval.

### 2. Overall AQI Calculation

The overall AQI is determined by the highest calculated pollutant sub-index among the pollutants supported by the calculation engine.

\[
AQI = \max(I_p)
\]

For the pollutant set implemented in the engine:

\[
AQI = \max
\left(
I_{PM2.5},
I_{PM10},
I_{NO2},
I_{SO2},
I_{CO}
\right)
\]

The pollutant associated with the highest sub-index is identified as the dominant pollutant.

\[
p_{dominant} = \arg\max_p(I_p)
\]

### 3. AQI Classification

The calculated AQI is mapped to the corresponding classification implemented in the application.

| AQI Range | Classification |
|---|---|
| 0–50 | Good |
| 51–100 | Satisfactory |
| 101–200 | Moderate |
| 201–300 | Poor |
| 301–400 | Very Poor |
| 401–500 | Severe |

The classification is used to determine the corresponding visual presentation and contextual health guidance.

> The calculation is based on the breakpoint methodology implemented in the project. The application should not be interpreted as an official monitoring or certification system.

---

## API Specification

### Endpoint

`POST /api/v1/aqi/calculate`

The endpoint accepts a structured multi-pollutant payload and returns the calculated AQI, pollutant sub-indices, dominant pollutant and advisory information.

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

### Response Components

| Field | Description |
|---|---|
| `overall_aqi` | Calculated overall AQI |
| `category` | AQI classification |
| `dominant_pollutant` | Pollutant associated with the highest sub-index |
| `sub_indices` | Calculated sub-indices for supported pollutants |
| `color_hex` | Color representation used by the interface |
| `health_advisory` | Classification-based advisory |
| `actionable_guidance` | Contextual guidance associated with the result |

### Interactive API Documentation

FastAPI automatically exposes interactive documentation for testing and exploring the endpoint.

<p align="center">
  <img src="swagger_docs_preview.png" alt="AirPulse Swagger API Documentation" width="800"/>
</p>

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI Schema: `http://127.0.0.1:8000/openapi.json`

---

## Dashboard

The Streamlit interface provides a visual layer for interacting with the AQI calculation engine and exploring the resulting air quality indicators.

### Dashboard Capabilities

- AQI severity visualization.
- Pollutant sub-index comparison.
- Dominant pollutant identification.
- Interactive pollutant input controls.
- What-if pollutant scenarios.
- Dynamic AQI interpretation and health guidance.

<p align="center">
  <img src="dashboard_preview.png" alt="AirPulse Streamlit Dashboard Preview" width="800"/>
</p>

The dashboard allows users to explore how different pollutant concentration inputs affect the resulting AQI calculation and classification.

---

## Dataset

The project includes `air_quality_dataset.csv`, containing multi-pollutant air quality data used within the application.

The dataset includes pollutant and environmental variables represented in the application, including:

- PM2.5
- PM10
- NO2
- SO2
- CO
- NOx
- VOCs
- CO2
- Temperature

The dataset supports the application's pollutant analysis and interactive exploration.

> Dataset provenance, collection methodology and measurement context should be considered before interpreting the observations as representative of real-world environmental conditions.

---

## Technology Stack

| Technology | Application |
|---|---|
| Python 3.12 | Core application development |
| FastAPI | REST API development |
| Pydantic | Request validation and data schemas |
| Streamlit | Interactive dashboard |
| Plotly | Interactive visualizations |
| Uvicorn | ASGI server |
| Pandas | Data processing and manipulation |

---



## Repository Structure

```mermaid
flowchart TD
    A["air-quality-intelligence-engine"]:::root

    A --> B["api.py<br/>FastAPI backend & AQI engine"]
    A --> C["app.py<br/>Streamlit dashboard"]
    A --> D["air_quality_dataset.csv<br/>Air quality dataset"]
    A --> E["dashboard_preview.png<br/>Dashboard screenshot"]
    A --> F["swagger_docs_preview.png<br/>API documentation screenshot"]
    A --> G["requirements.txt<br/>Dependencies"]
    A --> H["README.md<br/>Project documentation"]

    classDef root fill:#2563eb,color:#ffffff,stroke:#1d4ed8,stroke-width:2px
```


---

## Getting Started

### Prerequisites

- Python 3.12
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/AshutoshTembhekar/air-quality-intelligence-engine.git

cd air-quality-intelligence-engine
```

### 2. Install Dependencies

```bash
py -3.12 -m pip install -r requirements.txt
```

### 3. Launch the FastAPI Backend

```bash
py -3.12 -m uvicorn api:app --reload --port 8000
```

The API will be available at:

- API: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI Schema: `http://127.0.0.1:8000/openapi.json`

### 4. Launch the Streamlit Dashboard

Open a separate terminal in the project directory:

```bash
py -3.12 -m streamlit run app.py
```

The dashboard will be available at:

`http://localhost:8501`

---

## Limitations

- AQI results depend on the pollutant measurements and inputs provided to the calculation engine.
- The AQI calculation is limited to the pollutant parameters and breakpoint logic implemented in the application.
- The dominant pollutant represents the pollutant with the highest calculated sub-index, not necessarily the pollutant responsible for all observed environmental conditions.
- Health advisories are generalized contextual guidance and are not personalized medical recommendations.
- The included dataset should not be assumed to represent real-time city-level monitoring unless its provenance and temporal coverage establish that.
- The application is an analytical and educational tool, not a replacement for official air quality monitoring systems.

---

## Future Scope

- Integrate live air quality data sources.
- Add historical AQI trend analysis.
- Expand pollutant coverage and analytical comparisons.
- Introduce geospatial air quality visualization.
- Add automated testing for API validation and AQI calculation logic.
- Improve data provenance, monitoring and error handling.

---

## Author

**Ashutosh Tembhekar**

Data Analytics | Python | SQL | Statistical Analysis

[GitHub](https://github.com/AshutoshTembhekar) | [LinkedIn](https://www.linkedin.com/in/ashutoshtembhekar/)

---

