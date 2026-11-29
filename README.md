# PermissionWise

**See what changed. Know what it means.**

PermissionWise is an Android privacy assistant designed to help users understand app permissions, identify potential privacy risks, and make more informed decisions about their digital privacy.

## The Problem

App permissions often contain technical terms that are difficult for everyday users to understand. Users may grant permissions without knowing what access they provide or whether that access is necessary.

PermissionWise aims to make this information easier to understand through clear explanations and evidence-backed analysis.

## Features

### Implemented

- **Permission Explanations** – Understand Android permissions through simple descriptions.
- **Privacy Risk Analysis** – Identify potential risks associated with individual permissions and permission combinations.
- **Permission Knowledge Base** – Retrieve structured permission information.
- **Evidence-Based Results** – Access supporting information linked to official Android documentation.
- **Backend API** – Analyse permissions through a FastAPI backend.

### In Development

- Automatic scanning of installed Android applications.
- App-version permission comparison interface.
- Privacy-policy comparison.
- Multilingual explanations, including English and Kannada.

## App Preview

| Scan | Analysis Result | Settings |
|---|---|---|
| ![Scan Screen](docs/screenshots/scan.png) | ![Analysis Result](docs/screenshots/analysis.png) | ![Settings](docs/screenshots/settings.png) |

## Technology Stack

| Component | Technologies |
|---|---|
| Android Frontend | React Native, Expo |
| Backend | Python, FastAPI |
| Testing | Pytest |
| Platform | Android |

## Architecture

PermissionWise uses a React Native Android application connected to a Python FastAPI backend. The backend processes permission information, evaluates potential risks, and returns structured analysis with supporting evidence.

## Getting Started

### Prerequisites

- Python
- Node.js and npm
- Expo development environment
- Android device or emulator

### 1. Clone the Repository

```bash
git clone https://github.com/deeksha-drs/PermissionWise.git
cd PermissionWise
```

### 2. Run the Backend

Install the backend dependencies and start the server:

```bash
python -m pip install fastapi uvicorn pytest
python -m uvicorn backend.main:app --reload
```

API documentation:

`http://127.0.0.1:8000/docs`

### 3. Run the Frontend

```bash
cd frontend
npm install
npx expo start
```

Configure `EXPO_PUBLIC_API_URL` in your local environment to point to the backend `/analyse` endpoint. For physical-device testing, use a backend address reachable from your device.

## Development Status

PermissionWise is currently under active development. The backend permission analysis and Android manual-analysis workflow have been implemented and tested on a physical Android device.

Additional scanning, comparison, and multilingual capabilities are being developed.

## About

Built by **Deeksha R Sharma**

**Understand · Compare · Verify**