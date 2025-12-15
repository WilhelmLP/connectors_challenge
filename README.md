# Connectors Engineer – Data Pipeline with Spark & Delta Lake

## Overview

This project implements a complete data pipeline that extracts Nuclear Outages
data from the EIA Open Data API, processes it with Apache Spark, stores it using
Delta Lake, and exposes the data through a REST API built with FastAPI.

The solution is designed following SOLID principles and a layered architecture,
with clear separation between ingestion, transformation, storage, and API access.
Special care was taken to handle real-world constraints, particularly when
working in Windows environments.

---

## Architecture

connectors_engineer/
│
├── app/
│ ├── api/ # FastAPI routes and schemas
│ ├── core/ # Configuration and filesystem paths
│ ├── data/ # Data writers (Delta Lake)
│ ├── ingestion/ # API client, extractor, validation
│ ├── services/ # Business logic layer
│ ├── spark/ # Spark session configuration
│ └── transformations/ # Spark transformations
│
├── tests/
│ ├── ingestion/ # API client and extractor tests
│ ├── spark/ # Spark DataFrame tests
│ └── delta/ # Delta Lake tests (skipped on Windows)
│
├── main.py # FastAPI application entry point
├── validate_delta_read.py
├── pytest.ini
├── requirements.txt
└── README.md


---

## Technology Stack

- Python 3.11
- Apache Spark 3.5.7
- Delta Lake 3.1.0
- PySpark
- FastAPI
- Pytest
- Loguru

---

## Environment Setup

### 1. Create and activate virtual environment


python -m venv venv
venv\Scripts\activate

### 2. Install dependencies
pip install -r requirements.txt

### 3. Environment variables
Create a .env file at the project root:

EIA_API_KEY=your_api_key_here
EIA_BASE_URL=https://api.eia.gov/v2

### Testing
Run all automated tests

pytest -v
Expected behavior on Windows:
* Ingestion tests: PASS
* Spark DataFrame tests: PASS
* Delta Lake tests: SKIPPED

Delta Lake limitation on Windows

Delta Lake relies on Hadoop native filesystem operations, which are not fully
supported on Windows. For this reason:

* Automated Delta tests are explicitly skipped on Windows
* Storage correctness is validated through a dedicated Spark read script
* Delta tests can be fully executed in Linux or Docker environments

This behavior is intentional and documented.

### Manual Delta Validation

To validate Delta Lake storage manually:

python validate_delta_read.py


Note:
This script is intended to be executed in Linux-based environments. On Windows,
it may fail due to Hadoop native IO limitations.

Running the API

Start the FastAPI application from the project root:

python -m uvicorn main:app --reload

The API will be available at:

http://127.0.0.1:8000/docs#/

Available Endpoints
GET /data

Retrieve outage data with optional filters:

-facility
-start_date
-end_date
-limit

-Example:

/data?facility=46&limit=10

POST /refresh

Placeholder endpoint to trigger data refresh from the source API.

### Design Decisions

* SOLID architecture and clear separation of concerns
* Service layer between API and Spark
* Delta Lake used for ACID-compliant storage
* Explicit handling of Windows limitations
* Absolute filesystem paths to avoid runtime ambiguity
* Integration tests prioritized over mocked pipelines

Notes

This project focuses on correctness, clarity, and real-world engineering trade-offs
rather than forcing unsupported configurations in local environments.

## Future Improvements

- Containerized execution using Docker
- CI/CD pipeline for automated testing
- Incremental data ingestion using Delta MERGE
- Cloud deployment (Azure / AWS)
- Authentication and authorization for API endpoints


Author
Guillermo Linares - Data Engineer / Data Architect