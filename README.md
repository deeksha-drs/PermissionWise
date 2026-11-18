# PermissionWise

### See what changed. Know what it means.

**Understand · Compare · Verify**

PermissionWise is an independent project that aims to make Android application permissions and privacy practices easier to understand.

Every day, we grant applications access to sensitive parts of our devices — contacts, location, camera, microphone and more. But do we really understand why these permissions are requested, what they mean for our privacy, or how they change between application versions?

PermissionWise aims to bridge this gap through evidence-backed explanations, privacy comparisons and accessible insights.

---

## The Problem

Understanding app permissions and privacy policies isn't always easy for everyday users.

- Why does an application need access to certain device resources?
- What does a particular permission actually allow?
- Have an application's permissions changed between versions?
- Has its privacy policy changed how it collects, shares or retains data?
- How can users distinguish verified information from assumptions?

PermissionWise aims to make these questions easier to answer.

## What PermissionWise Aims to Do

### Understand

Explain Android application permissions in simple language, with context, supporting evidence and uncertainty indicators.

### Compare

Compare application permission records and privacy-policy versions to identify additions, removals and meaningful changes.

### Verify

Connect findings to reliable sources, distinguish facts from inferences and communicate uncertainty transparently.

## Key Features

### Implemented

- Android permission knowledge base containing 14 permissions.
- Individual permission retrieval and analysis.
- Contextual privacy risk assessment.
- App-category permission expectation analysis.
- Permission combination detection.
- Structured evidence retrieval with official Android documentation references.
- App-version permission comparison.
- Detection of added, removed and unchanged permissions.
- FastAPI backend with interactive API documentation.
- Automated testing using pytest.

### Planned

- APK-based permission inspection.
- Application search and automated permission retrieval.
- Privacy-policy comparison and summarisation.
- Evidence-linked multilingual explanations in English and Kannada.
- User-friendly frontend.
- Android application integration.

*Features are being developed progressively. Implemented backend functionality does not imply that all planned capabilities are available in the current application.*

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core permission analysis |
| FastAPI | Backend API development |
| Uvicorn | API server |
| Pydantic | Request validation |
| pytest | Automated testing |
| Git & GitHub | Version control and project management |

## Backend Architecture

The current backend follows a modular structure:

```text
PermissionWise/
│
├── backend/
│   ├── main.py
│   ├── permission_data.py
│   ├── test_permission_data.py
│   └── test_version_comparison.py
│
├── README.md
└── ...
```

**Core modules:**

- `permission_data.py` — Permission knowledge base, risk assessment, evidence retrieval, combination analysis and version comparison.
- `main.py` — FastAPI application and API endpoints.
- `test_permission_data.py` — Tests for existing permission analysis functionality.
- `test_version_comparison.py` — Tests for version comparison functionality.

## API Endpoints

The current FastAPI backend provides the following endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Welcome and server status |
| GET | `/health` | API health check |
| GET | `/permissions` | Retrieve all known permissions |
| GET | `/permissions/{permission_name}` | Retrieve an individual permission |
| POST | `/analyse` | Analyse application permissions |
| POST | `/risk` | Assess an individual permission's risk |
| GET | `/evidence/{permission_name}` | Retrieve permission evidence |
| POST | `/compare` | Compare two application versions |
| GET | `/about` | Project information |

### Interactive API Documentation

FastAPI automatically provides interactive API documentation.

After starting the local server, visit:

`http://127.0.0.1:8000/docs`

This allows developers to explore and test the available endpoints.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd PermissionWise
```

Replace the placeholder with the actual repository URL.

### 2. Install dependencies

```bash
python -m pip install fastapi uvicorn pytest
```

### 3. Start the backend server

From the project root directory:

```bash
python -m uvicorn backend.main:app --reload
```

### 4. Open API documentation

Visit:

`http://127.0.0.1:8000/docs`

### 5. Run automated tests

From the project root directory:

```bash
pytest -v
```

## Testing Progress

**Current backend testing milestone:**

- 15 automated tests passed.
- Permission analysis functionality tested.
- Permission combination detection tested.
- Version comparison functionality tested.
- FastAPI endpoints manually tested through Swagger UI.

*Test results represent the development checkpoint and may change as the project evolves.*

## Project Development Roadmap

- [x] Android permission knowledge base
- [x] Individual permission analysis
- [x] Contextual risk assessment
- [x] Permission combination analysis
- [x] Evidence retrieval
- [x] App-version permission comparison
- [x] Automated backend tests
- [x] FastAPI integration
- [ ] Frontend development
- [ ] Frontend-backend integration
- [ ] APK-based permission inspection
- [ ] Privacy-policy comparison
- [ ] English and Kannada explanations
- [ ] Final testing and deployment

## About the Developer

Hi! I'm **Deeksha R Sharma**, an aspiring Artificial Intelligence and Machine Learning developer interested in exploring research and building technology that solves meaningful real-world problems.

I'm curious about how AI and emerging technologies can be applied beyond theoretical concepts to address challenges people encounter in everyday life.

PermissionWise began as an idea during Colossus 3.0, inspired by a simple question: Do we really understand the permissions we grant to the applications we use every day?

What started as a hackathon idea has become an independent development journey. Through this project, I aim to explore, research and develop a practical solution while continuously strengthening my technical skills.

I see PermissionWise as more than just a software project — it's an opportunity to turn curiosity into something meaningful.

---

**PermissionWise — Understand. Compare. Verify.**

*See what changed. Know what it means.*
